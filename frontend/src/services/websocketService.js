let socket = null;

export const connectAuctionSocket = (
  auctionId,
  onMessage
) => {
  socket = new WebSocket(
    `ws://127.0.0.1:8000/ws/auction/${auctionId}`
  );

  socket.onopen = () => {
    console.log("WebSocket Connected");
  };

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    onMessage(data);
  };

  socket.onclose = () => {
    console.log("WebSocket Closed");
  };
};

export const sendBidUpdate = (data) => {
  if (socket && socket.readyState === WebSocket.OPEN) {
    socket.send(JSON.stringify(data));
  }
};

export const disconnectSocket = () => {
  if (socket) {
    socket.close();
  }
};