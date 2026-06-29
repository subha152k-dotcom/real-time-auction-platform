import { useState } from "react";
import { getWonAuctions } from "../../services/winnerService";

function Winner() {
  const [userId, setUserId] = useState("");
  const [winners, setWinners] = useState([]);

  const loadWonAuctions = async () => {
    try {
      const response = await getWonAuctions(userId);
      setWinners(response);
    } catch (error) {
      console.error(error);
      alert("Failed To Load Won Auctions");
    }
  };

  return (
    <div className="container mt-4">
      <h2>Won Auctions</h2>

      <input
        type="text"
        className="form-control mb-3"
        placeholder="User ID"
        value={userId}
        onChange={(e) => setUserId(e.target.value)}
      />

      <button
        className="btn btn-primary mb-3"
        onClick={loadWonAuctions}
      >
        Load Won Auctions
      </button>

      {winners.map((item) => (
        <div
          key={item.id}
          className="card p-3 mb-2"
        >
          <p><strong>Auction ID:</strong> {item.auction_id}</p>
          <p><strong>Winning Bid:</strong> ₹{item.winning_bid}</p>
          <p><strong>Completed:</strong> {item.completed_at}</p>
        </div>
      ))}
    </div>
  );
}

export default Winner;