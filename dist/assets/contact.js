(() => {
  const form = document.getElementById("contact-form");
  if (!form) return;
  const byId = id => document.getElementById(id);
  const fields = form.elements;
  const params = new URLSearchParams(location.search);
  const mission = fields.namedItem("mission");
  const validMissions = new Set(Array.from(mission.options, option => option.value));
  const origine = params.get("origine") || "/contact/";
  fields.namedItem("origine").value = /^\/(?:[a-z0-9-]+\/)*(?:#[\w-]+)?$/.test(origine) && origine.length <= 200 ? origine : "/contact/";
  const initialMission = params.get("mission") || "";
  if (validMissions.has(initialMission)) mission.value = initialMission;
  fields.namedItem("intent").value = params.get("intent") === "question" ? "question" : "devis";
  const submit = byId("cf-submit"), status = byId("cf-status"), transport = byId("cf-transport");
  const editTopic = byId("cf-edit-topic"), topic = byId("cf-topic");
  const textControls = [...form.querySelectorAll("input:not([type=hidden]):not([type=radio]),select,textarea")].filter(field => field.name !== "adresse_site");
  let mode = "pending", busy = false, delivered = false, editing = false, requestId = "";
  form.noValidate = true;

  function clearIssue(field) {
    field.removeAttribute("aria-invalid");
    const error = byId(field.id + "-error");
    if (error) { error.hidden = true; error.textContent = ""; }
  }
  function showIssue(field, message) {
    field.setAttribute("aria-invalid", "true");
    const error = byId(field.id + "-error");
    if (error) { error.textContent = message; error.hidden = false; }
  }
  function announce(message, error = false) {
    status.textContent = message;
    status.hidden = !message;
    status.toggleAttribute("data-error", error);
  }
  function setButton() {
    submit.disabled = busy || delivered || mode === "pending" || mode === "unavailable";
    submit.textContent = busy ? "Transmission en cours…" : mode === "live" ? "Envoyer ma demande" : "Vérifier ma demande";
  }
  function sync() {
    const quote = fields.namedItem("intent").value === "devis";
    form.querySelectorAll("[data-devis]").forEach(box => {
      box.hidden = !quote;
      box.querySelectorAll("input").forEach(field => {field.disabled = !quote; if (!quote) clearIssue(field);});
    });
    fields.namedItem("commune").required = quote;
    mission.required = quote;
    topic.hidden = quote;
    byId("cf-mission-label").textContent = quote ? "Prestation" : "Prestation concernée (facultatif)";
    byId("cf-topic-text").textContent = mission.value ? "Au sujet de « " + mission.selectedOptions[0].textContent + " »" : "Question générale";
    editTopic.textContent = editing ? "Fermer le choix" : mission.value ? "Modifier" : "Préciser le sujet";
    editTopic.setAttribute("aria-expanded", String(editing));
    mission.closest("label").hidden = !quote && !editing;
    byId("cf-message-label").textContent = quote ? "Votre projet" : "Votre question";
    fields.namedItem("message").placeholder = quote ? "Décrivez le terrain, votre besoin et la décision à prendre." : "Que souhaitez-vous savoir ?";
  }
  function resetSubmission(event) {
    if (busy) return;
    if (event.target.name) clearIssue(event.target);
    if (delivered || !status.hidden) announce("");
    delivered = false; requestId = ""; setButton();
  }
  form.addEventListener("input", resetSubmission);
  form.addEventListener("change", event => {
    resetSubmission(event);
    if (event.target.name === "intent") {editing = false; clearIssue(mission);}
    sync();
  });
  editTopic.addEventListener("click", () => {editing = !editing; sync(); if (editing) mission.focus();});
  sync();

  async function checkTransport() {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 6500);
    try {
      const result = await fetch(form.action, {method:"HEAD", cache:"no-store", credentials:"same-origin", signal:controller.signal});
      const signal = result.headers.get("X-Altigram-Contact");
      if (signal === "smtp" && result.ok) mode = "live";
      else if (signal === "unavailable" || (signal !== "demo" && form.dataset.mode === "live")) mode = "unavailable";
      else mode = "demo";
    } catch {mode = form.dataset.mode === "live" ? "unavailable" : "demo";}
    finally {clearTimeout(timer);}
    transport.textContent = mode === "live" ? "Envoi direct à Gérald Ladoul." : mode === "demo" ? "Mode démonstration · aucun message envoyé." : "La messagerie est temporairement indisponible. Réessayez plus tard.";
    setButton();
  }
  checkTransport();

  function validate() {
    let first = null;
    for (const field of textControls) {
      if (field.disabled) continue;
      clearIssue(field);
      const value = field.value.trim();
      let error = "";
      if (field.required && !value) error = field === mission ? "Choisissez une prestation." : "Renseignez ce champ.";
      if (field.type === "email" && value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) error = "Vérifiez votre adresse e-mail.";
      if (!field.validity.valid && !error) error = "Vérifiez la saisie de ce champ.";
      if (/\p{Cc}/u.test(field.tagName === "TEXTAREA" ? value.replace(/[\r\n\t]/g, "") : value)) error = "Retirez les caractères de contrôle.";
      if (error) {showIssue(field, error); if (!first) first = field;}
    }
    return first;
  }
  function focusError(field) {
    const details = field.closest("details");
    if (details) details.open = true;
    if (field === mission && fields.namedItem("intent").value === "question") {editing = true; sync();}
    field.focus();
  }
  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (busy || delivered || mode === "pending" || mode === "unavailable") return;
    const invalid = validate();
    if (invalid) {
      announce("Vérifiez les champs signalés. Votre saisie est conservée.", true);
      focusError(invalid); return;
    }
    if (mode === "demo") {
      announce("Démonstration terminée. Votre demande est prête. Aucun e-mail n’a été envoyé et vos coordonnées restent dans cette page.");
      status.focus(); return;
    }
    if (!requestId) {
      const bytes = new Uint8Array(16);
      crypto.getRandomValues(bytes);
      requestId = Array.from(bytes, byte => byte.toString(16).padStart(2, "0")).join("");
    }
    const body = new URLSearchParams(new FormData(form));
    body.set("request_id", requestId);
    busy = true; setButton(); announce("");
    try {
      const response = await fetch(form.action, {method:"POST", credentials:"same-origin", headers:{"X-Altigram-Request":"contact","Accept":"application/json"}, body});
      const data = await response.json();
      if (response.ok && data.sent === true) {
        delivered = true;
        announce("Votre demande a été acceptée par la messagerie. Gérald Ladoul pourra vous répondre à l’adresse indiquée.");
        status.focus();
      } else {
        announce(data.message || "La transmission a échoué. Votre saisie est conservée.", true);
        let first = null;
        for (const [name, issue] of Object.entries(data.errors || {})) {
          const field = fields.namedItem(name);
          if (field && field.id) {showIssue(field, issue); if (!first) first = field;}
        }
        if (first) focusError(first); else status.focus();
      }
    } catch {
      announce("La confirmation n’a pas pu être lue. Votre saisie est conservée. Vous pouvez réessayer.", true); status.focus();
    } finally {busy = false; setButton();}
  });
})();
