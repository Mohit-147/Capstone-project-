document.addEventListener("DOMContentLoaded", function () {

  // Inject chatbot HTML
  document.body.insertAdjacentHTML("beforeend", `
    <div id="chatbot-btn">🎓</div>

    <div id="chatbot-box">
      <div class="chat-header">SVSU Assist</div>

      <div class="chat-body" id="chat-body">
        <div class="bot-msg">Hey 👋 How can I help you?</div>
      </div>

      <div class="chat-input">
        <input type="text" id="user-input" placeholder="Type a message..." />
        <button id="send-btn">Send</button>
      </div>
    </div>
  `);

  const btn = document.getElementById("chatbot-btn");
  const box = document.getElementById("chatbot-box");
  const sendBtn = document.getElementById("send-btn");

  // Toggle chatbot
  btn.onclick = () => {
    box.classList.toggle("active");
  };

  // Send message
  sendBtn.onclick = () => {
    const input = document.getElementById("user-input");
    const chatBody = document.getElementById("chat-body");

    if (input.value.trim() === "") return;

    const userMsg = document.createElement("div");
    userMsg.className = "user-msg";
    userMsg.textContent = input.value;

    chatBody.appendChild(userMsg);

    const botMsg = document.createElement("div");
    botMsg.className = "bot-msg";
    botMsg.textContent = "Got it! 👍";

    setTimeout(() => {
      chatBody.appendChild(botMsg);
      chatBody.scrollTop = chatBody.scrollHeight;
    }, 400);

    input.value = "";
  };

});