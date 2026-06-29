import { useState } from "react";
import { placeBid } from "../../services/bidService";

function PlaceBid() {
  const [formData, setFormData] = useState({
    auction_id: "",
    bid_amount: "",
  });

  const [success, setSuccess] = useState("");

  const handleSubmit = async () => {
    if (!formData.auction_id || !formData.bid_amount) {
      alert("Please fill all fields");
      return;
    }

    try {
      await placeBid(formData);

      setSuccess("🎉 Your bid has been placed successfully!");

      setFormData({
        auction_id: "",
        bid_amount: "",
      });
    } catch (error) {
      console.error(error);
      alert("Bid Failed");
    }
  };

  const clearForm = () => {
    setFormData({
      auction_id: "",
      bid_amount: "",
    });

    setSuccess("");
  };

  return (
    <div className="container mt-4 mb-5">

      <div
        className="text-center shadow-sm p-4 mb-4"
        style={{
          background: "#FFF4EC",
          borderRadius: "20px",
        }}
      >
        <h2 className="fw-bold">
          🔨 Place Your Bid
        </h2>

        <p className="text-muted mb-0">
          Enter your auction details and submit your highest bid.
        </p>
      </div>

      {success && (
        <div className="alert alert-success">
          {success}
        </div>
      )}

      <div className="row">

        <div className="col-lg-7">

          <div
            className="card shadow border-0"
            style={{
              background: "#EAF8EE",
              borderRadius: "20px",
            }}
          >

            <div className="card-body">

              <h4 className="mb-4">
                Bid Information
              </h4>

              <label className="fw-bold">
                Auction ID
              </label>

              <input
                type="text"
                className="form-control mb-3"
                placeholder="Enter Auction ID"
                value={formData.auction_id}
                onChange={(e) =>
                  setFormData({
                    ...formData,
                    auction_id: e.target.value,
                  })
                }
              />

              <label className="fw-bold">
                Bid Amount
              </label>

              <input
                type="number"
                className="form-control mb-4"
                placeholder="Enter Bid Amount"
                value={formData.bid_amount}
                onChange={(e) =>
                  setFormData({
                    ...formData,
                    bid_amount: e.target.value,
                  })
                }
              />

              <div className="d-flex gap-3">

                <button
                  className="btn"
                  style={{
                    background: "#FF9E57",
                    color: "white",
                    width: "100%",
                  }}
                  onClick={handleSubmit}
                >
                  🔨 Place Bid
                </button>

                <button
                  className="btn btn-outline-secondary"
                  onClick={clearForm}
                >
                  Reset
                </button>

              </div>

            </div>

          </div>

        </div>

        <div className="col-lg-5">

          <div
            className="card shadow border-0 mb-4"
            style={{
              background: "#FFF8F3",
              borderRadius: "20px",
            }}
          >
            <div className="card-body">

              <h5>📋 Bid Summary</h5>

              <hr />

              <p>
                <strong>Auction ID</strong>
              </p>

              <p>
                {formData.auction_id || "-"}
              </p>

              <p>
                <strong>Bid Amount</strong>
              </p>

              <h4 style={{ color: "#FF7B54" }}>
                ₹ {formData.bid_amount || 0}
              </h4>

            </div>
          </div>

          <div
            className="card shadow border-0"
            style={{
              background: "#FFF4EC",
              borderRadius: "20px",
            }}
          >

            <div className="card-body">

              <h5>💡 Bid Tips</h5>

              <hr />

              <ul>
                <li>Bid higher than the current price.</li>
                <li>Check Auction ID carefully.</li>
                <li>Once submitted, bids cannot be edited.</li>
                <li>Highest valid bid wins.</li>
              </ul>

              <hr />

              <h6>🕒 Current Time</h6>

              <p>
                {new Date().toLocaleString()}
              </p>

            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default PlaceBid;