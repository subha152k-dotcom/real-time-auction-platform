import { useState } from "react";
import { getBidHistory } from "../../services/bidService";

function BidHistory() {
  const [auctionId, setAuctionId] = useState("");
  const [bids, setBids] = useState([]);

  const fetchHistory = async () => {
    try {
      const response = await getBidHistory(auctionId);
      setBids(response);
    } catch (error) {
      console.error(error);
      alert("Failed To Load Bid History");
    }
  };

  return (
    <div className="container mt-4">
      <h2>Bid History</h2>

      <input
        type="text"
        placeholder="Auction ID"
        className="form-control mb-3"
        value={auctionId}
        onChange={(e) => setAuctionId(e.target.value)}
      />

      <button
        className="btn btn-primary mb-3"
        onClick={fetchHistory}
      >
        Load History
      </button>

      {bids.map((bid, index) => (
        <div
          key={index}
          className="card p-3 mb-2"
        >
          <p><strong>Bidder:</strong> {bid.bidder_id}</p>
          <p><strong>Amount:</strong> ₹{bid.bid_amount}</p>
          <p><strong>Time:</strong> {bid.created_at}</p>
        </div>
      ))}
    </div>
  );
}

export default BidHistory;