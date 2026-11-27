(() => {
  const apiBase = (window.NEUROPREVENT_API_URL || "http://127.0.0.1:8000/api/v1").replace(/\/$/, "");

  // Menu responsivo
  const toggle = document.querySelector(".menu-toggle");
  const links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", () => {
      const open = links.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "✕" : "☰";
    });
    links.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
      links.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.textContent = "☰";
    }));
  }

  const screeningForm = document.querySelector("#screening-form");
  const screeningFeedback = document.querySelector("#screening-feedback");
  const screeningResult = document.querySelector("#screening-result");
  const screeningButton = document.querySelector("#screening-submit");

  screeningForm?.addEventListener("submit", async event => {
    event.preventDefault();
    screeningFeedback.textContent = "";
    screeningFeedback.className = "form-feedback";
    screeningResult.hidden = true;

    const formData = new FormData(screeningForm);
    const answers = ["q1", "q2", "q3", "q4", "q5"].map(key => formData.get(key));
    if (answers.some(value => value !== "true" && value !== "false")) {
      screeningFeedback.textContent = "Responda às cinco afirmações antes de enviar.";
      screeningFeedback.classList.add("error");
      return;
    }

    screeningButton.disabled = true;
    screeningButton.textContent = "Enviando...";
    try {
      const response = await fetch(`${apiBase}/screenings/demo`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ answers: answers.map(value => value === "true") })
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Não foi possível processar as respostas.");
      screeningResult.innerHTML = "";
      const title = document.createElement("h4");
      title.textContent = `Sinal demonstrativo: ${data.signal}`;
      const message = document.createElement("p");
      message.textContent = data.message;
      const count = document.createElement("p");
      count.textContent = `Respostas afirmativas: ${data.affirmative_answers} de 5.`;
      const list = document.createElement("ul");
      data.next_steps.forEach(step => {
        const item = document.createElement("li");
        item.textContent = step;
        list.appendChild(item);
      });
      const disclaimer = document.createElement("p");
      disclaimer.textContent = data.disclaimer;
      screeningResult.append(title, message, count, list, disclaimer);
      screeningResult.hidden = false;
      screeningFeedback.textContent = "Respostas processadas pela API. Elas não foram salvas.";
      screeningFeedback.classList.add("success");
    } catch (error) {
      screeningFeedback.textContent = `${error.message} Verifique se a API está em execução.`;
      screeningFeedback.classList.add("error");
    } finally {
      screeningButton.disabled = false;
      screeningButton.innerHTML = 'Enviar respostas <span>→</span>';
    }
  });

  const servicesForm = document.querySelector("#services-form");
  const servicesFeedback = document.querySelector("#services-feedback");
  const serviceResults = document.querySelector("#service-results");

  servicesForm?.addEventListener("submit", async event => {
    event.preventDefault();
    servicesFeedback.textContent = "Consultando o banco de dados...";
    servicesFeedback.className = "form-feedback";
    serviceResults.innerHTML = "";
    const formData = new FormData(servicesForm);
    const params = new URLSearchParams();
    const city = String(formData.get("city") || "").trim();
    const type = String(formData.get("service_type") || "").trim();
    if (city) params.set("city", city);
    if (type) params.set("service_type", type);

    try {
      const response = await fetch(`${apiBase}/services?${params.toString()}`);
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Falha ao consultar os serviços.");
      if (!data.length) {
        servicesFeedback.textContent = "Nenhum serviço encontrado com esses filtros.";
        serviceResults.innerHTML = '<p class="empty-state">O banco pode ainda não conter registros. Cadastre dados oficiais verificados para exibi-los aqui.</p>';
        return;
      }
      servicesFeedback.textContent = `${data.length} serviço(s) encontrado(s).`;
      data.forEach(service => {
        const card = document.createElement("article");
        card.className = "service-item";
        const name = document.createElement("h4");
        name.textContent = service.name;
        const typeLine = document.createElement("p");
        typeLine.textContent = service.service_type;
        const address = document.createElement("p");
        address.textContent = `${service.address} — ${service.city}/${service.state}`;
        card.append(name, typeLine, address);
        serviceResults.appendChild(card);
      });
    } catch (error) {
      servicesFeedback.textContent = `${error.message} Verifique se a API e o PostgreSQL estão em execução.`;
      servicesFeedback.classList.add("error");
    }
  });
})();
