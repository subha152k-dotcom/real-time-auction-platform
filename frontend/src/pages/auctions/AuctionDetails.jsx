import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { getAuctionById } from "../../services/auctionDetailsService";

function AuctionDetails() {
  const [auction, setAuction] = useState(null);

  const [searchParams] = useSearchParams();
  const auctionId = searchParams.get("id");

  const loadAuction = async () => {
    try {
      const response = await getAuctionById(auctionId);
      setAuction(response);
    } catch (error) {
      console.error(error);
      alert("Auction Not Found");
    }
  };

  useEffect(() => {
    if (auctionId) {
      loadAuction();
    }
  }, [auctionId]);

  return (
    <div className="container mt-4">
      <h2>Auction Details</h2>

      {!auction && (
        <p>Loading Auction...</p>
      )}

      {auction && (
        <div className="card p-3">
          <h4>{auction.title}</h4>

          <p>{auction.description}</p>

          <p>
            <strong>Category:</strong> {auction.category}
          </p>

          <p>
            <strong>Starting Price:</strong> ₹{auction.starting_price}
          </p>

          <p>
            <strong>Current Price:</strong> ₹{auction.current_price}
          </p>

          <p>
            <strong>Status:</strong> {auction.status}
          </p>

          <p>
            <strong>Start Time:</strong> {auction.start_time}
          </p>

          <p>
            <strong>End Time:</strong> {auction.end_time}
          </p>
        </div>
      )}
    </div>
  );
}

export default AuctionDetails;