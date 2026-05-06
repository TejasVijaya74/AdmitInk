const sendMessage = async (input) => {
  const response = await fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ user_id: "student_123", message: input })
  });
  const data = await response.json();
  
  // If the agent is waiting for approval at the 'writer' node
  if (data.phase === "structuring") {
    setMessages([...messages, { text: "Review your outline. Approve to continue?", type: "system" }]);
  }
};
