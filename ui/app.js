const form = document.getElementById("chat-form");
const promptInput = document.getElementById("prompt");
const messages = document.getElementById("messages");
const citationsList = document.getElementById("citations");
const scenarioBar = document.getElementById("scenario-bar");
const sendButton = form.querySelector("button");

const scenarios = [
  {
    label: "Repeat yesterday's purchase",
    prompt: "I need to repeat yesterday's approved purchase. Please place the same items for the same cost center."
  },
  {
    label: "Check approval status",
    prompt: "Where is my approval in the queue?"
  },
  {
    label: "Order in ServiceNow",
    prompt: "We use ServiceNow. Can we order there and track status without leaving?"
  },
  {
    label: "Help me choose",
    prompt: "I need a compliant option for new laptops. What should I pick?"
  },
  {
    label: "Punchout flow",
    prompt: "Explain the punchout flow and what EDI documents are exchanged."
  },
  {
    label: "Pay invoice as guest",
    prompt: "How do I pay an invoice as a guest?"
  }
];

const addMessage = (text, role) => {
  const div = document.createElement("div");
  div.className = `message ${role}`;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
  return div;
};

const renderCitations = (citations) => {
  citationsList.innerHTML = "";
  citations.forEach((citation) => {
    const li = document.createElement("li");
    li.textContent = `[${citation.id}] ${citation.ref}`;
    citationsList.appendChild(li);
  });
};

const fetchResponse = async (prompt) => {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 10000);
  try {
    const response = await fetch("http://127.0.0.1:8000/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt }),
      signal: controller.signal
    });
    clearTimeout(timeout);
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.error || "Request failed");
    }
    return response.json();
  } catch (err) {
    clearTimeout(timeout);
    if (err.name === "AbortError") {
      throw new Error("Request timed out. Please try again.");
    }
    throw err;
  }
};

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const prompt = promptInput.value.trim();
  if (!prompt) return;
  addMessage(prompt, "user");
  promptInput.value = "";
  sendButton.disabled = true;
  sendButton.textContent = "...";
  const thinkingDiv = addMessage("Thinking...", "assistant thinking");
  try {
    const result = await fetchResponse(prompt);
    messages.removeChild(thinkingDiv);
    if (result.tool_call) {
      addMessage(`Tool: ${result.tool_call.tool}(${JSON.stringify(result.tool_call.args)})`, "tool");
    }
    addMessage(result.response, "assistant");
    renderCitations(result.citations || []);
  } catch (error) {
    messages.removeChild(thinkingDiv);
    addMessage(`Error: ${error.message}`, "error");
    renderCitations([]);
  } finally {
    sendButton.disabled = false;
    sendButton.textContent = "Send";
  }
});

const renderScenarios = () => {
  scenarios.forEach((scenario) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "scenario-chip";
    button.textContent = scenario.label;
    button.addEventListener("click", () => {
      promptInput.value = scenario.prompt;
      promptInput.focus();
    });
    scenarioBar.appendChild(button);
  });
};

renderScenarios();
