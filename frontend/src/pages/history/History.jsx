import { useEffect, useState } from "react";
import { getHistory } from "../../services/historyService";

function History() {
  const [history, setHistory] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const response = await getHistory();
      setHistory(response);
    } catch (error) {
      console.error(error);

      if (error.response) {
        alert(
          error.response.data.detail ||
            "Failed to load history."
        );
      } else {
        alert("Cannot connect to backend.");
      }
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="container mt-5 text-center">
        <h3>Loading History...</h3>
      </div>
    );
  }

  if (!history) {
    return (
      <div className="container mt-5 text-center">
        <h3>No History Found</h3>
      </div>
    );
  }

  const successRate =
    history.participated_auctions > 0
      ? Math.round(
          (history.won_auctions /
            history.participated_auctions) *
            100
        )
      : 0;

  return (
    <div className="container mt-4 mb-5">

      {/* Header */}

      <div
        className="shadow-sm p-4 mb-4 text-center"
        style={{
          background: "#FFF4EC",
          borderRadius: "20px",
        }}
      >
        <h1>📜 Auction History</h1>

        <p className="text-muted mb-0">
          Complete overview of your auction activities
        </p>
      </div>

      {/* Statistics */}

      <div className="row">

        <div className="col-lg-3 col-md-6 mb-3">
          <div
            className="card border-0 shadow h-100"
            style={{
              background: "#EAF8EE",
              borderRadius: "18px",
            }}
          >
            <div className="card-body text-center">
              <h2>📦</h2>
              <h5>Created</h5>
              <h2>{history.created_auctions}</h2>
            </div>
          </div>
        </div>

        <div className="col-lg-3 col-md-6 mb-3">
          <div
            className="card border-0 shadow h-100"
            style={{
              background: "#EAF8EE",
              borderRadius: "18px",
            }}
          >
            <div className="card-body text-center">
              <h2>🤝</h2>
              <h5>Participated</h5>
              <h2>{history.participated_auctions}</h2>
            </div>
          </div>
        </div>

        <div className="col-lg-3 col-md-6 mb-3">
          <div
            className="card border-0 shadow h-100"
            style={{
              background: "#EAF8EE",
              borderRadius: "18px",
            }}
          >
            <div className="card-body text-center">
              <h2>🏆</h2>
              <h5>Won</h5>
              <h2>{history.won_auctions}</h2>
            </div>
          </div>
        </div>

        <div className="col-lg-3 col-md-6 mb-3">
          <div
            className="card border-0 shadow h-100"
            style={{
              background: "#EAF8EE",
              borderRadius: "18px",
            }}
          >
            <div className="card-body text-center">
              <h2>❌</h2>
              <h5>Lost</h5>
              <h2>{history.lost_auctions}</h2>
            </div>
          </div>
        </div>

      </div>

      {/* Progress */}

      <div
        className="card border-0 shadow mt-4"
        style={{
          background: "#FFF8F3",
          borderRadius: "20px",
        }}
      >
        <div className="card-body">

          <h4>📈 Auction Success Rate</h4>

          <div className="progress mt-3" style={{ height: "25px" }}>
            <div
              className="progress-bar"
              style={{
                width: `${successRate}%`,
                background: "#FF9E57",
              }}
            >
              {successRate}%
            </div>
          </div>

        </div>
      </div>

      {/* Achievements */}

      <div className="row mt-4">

        <div className="col-lg-6 mb-3">

          <div
            className="card border-0 shadow"
            style={{
              background: "#EAF8EE",
              borderRadius: "20px",
            }}
          >

            <div className="card-body">

              <h4>🏅 Achievements</h4>

              <hr />

              <p>🥇 Auction Participant</p>

              <p>⭐ Trusted Bidder</p>

              <p>🔥 Active User</p>

              {history.won_auctions >= 1 && (
                <p>🏆 Winner Badge</p>
              )}

            </div>

          </div>

        </div>

        <div className="col-lg-6 mb-3">

          <div
            className="card border-0 shadow"
            style={{
              background: "#FFF4EC",
              borderRadius: "20px",
            }}
          >

            <div className="card-body">

              <h4>💡 Performance Summary</h4>

              <hr />

              <p>
                ✔ Created Auctions :
                <strong> {history.created_auctions}</strong>
              </p>

              <p>
                ✔ Participated :
                <strong> {history.participated_auctions}</strong>
              </p>

              <p>
                ✔ Auctions Won :
                <strong> {history.won_auctions}</strong>
              </p>

              <p>
                ✔ Auctions Lost :
                <strong> {history.lost_auctions}</strong>
              </p>

              <hr />

              <h5 style={{ color: "#FF7B54" }}>
                🌟 Keep bidding to climb the leaderboard!
              </h5>

            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default History;