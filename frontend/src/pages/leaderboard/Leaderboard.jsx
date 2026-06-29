import { useEffect, useState } from "react";
import { getLeaderboard } from "../../services/leaderboardService";

function Leaderboard() {
  const [leaders, setLeaders] = useState([]);

  useEffect(() => {
    fetchLeaderboard();
  }, []);

  const fetchLeaderboard = async () => {
    try {
      const response = await getLeaderboard();
      setLeaders(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const getMedal = (index) => {
    if (index === 0) return "🥇";
    if (index === 1) return "🥈";
    if (index === 2) return "🥉";
    return "🏅";
  };

  const getRankColor = (index) => {
    if (index === 0) return "#FFD700";
    if (index === 1) return "#C0C0C0";
    if (index === 2) return "#CD7F32";
    return "#8BC34A";
  };

  return (
    <div className="container mt-4 mb-5">

      <div
        className="text-center mb-5 p-4 shadow-sm"
        style={{
          background: "#FFF4EC",
          borderRadius: "20px",
        }}
      >
        <h1 className="fw-bold">🏆 Auction Leaderboard</h1>

        <p className="text-muted mb-2">
          Top Performing Auctions
        </p>

        <span
          className="badge"
          style={{
            background: "#FF9E57",
            fontSize: "15px",
            padding: "10px 18px",
          }}
        >
          Total Auctions : {leaders.length}
        </span>
      </div>

      <div className="row">

        {leaders.map((item, index) => (

          <div
            key={index}
            className="col-lg-4 col-md-6 mb-4"
          >

            <div
              className="card border-0 shadow-lg h-100"
              style={{
                borderRadius: "20px",
                background: "#EAF8EE",
                transition: "0.3s",
                minHeight: "300px",
              }}
            >

              <div className="card-body">

                <div className="d-flex justify-content-between align-items-center">

                  <h1>{getMedal(index)}</h1>

                  <span
                    className="badge"
                    style={{
                      background:
                        getRankColor(index),
                      color: "black",
                      fontSize: "14px",
                      padding:
                        "8px 14px",
                    }}
                  >
                    TOP #{index + 1}
                  </span>

                </div>

                <hr />

                <h3 className="fw-bold">
                  {item.auction_title}
                </h3>

                <small className="text-muted">
                  Highest Bid
                </small>

                <h1
                  className="fw-bold mt-2"
                  style={{
                    color: "#FF7B54",
                  }}
                >
                  ₹{item.highest_bid}
                </h1>

                <div className="mt-4">

                  <div className="d-flex justify-content-between align-items-center mb-3">

                    <span className="fw-bold">
                      🏆 Winner
                    </span>

                    <span
                      className="badge bg-success"
                      style={{
                        fontSize: "14px",
                      }}
                    >
                      {item.winner || "N/A"}
                    </span>

                  </div>

                  <div className="d-flex justify-content-between align-items-center">

                    <span className="fw-bold">
                      🔨 Total Bids
                    </span>

                    <span
                      className="badge"
                      style={{
                        background:
                          "#FF9E57",
                      }}
                    >
                      {item.total_bids}
                    </span>

                  </div>

                </div>

              </div>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
}

export default Leaderboard;