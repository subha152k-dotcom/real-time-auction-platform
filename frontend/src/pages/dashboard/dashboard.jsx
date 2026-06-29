import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getAnalytics } from "../../services/analyticsService";

function Dashboard() {
  const navigate = useNavigate();

  const [analytics, setAnalytics] = useState({
    total_auctions: 0,
    active_auctions: 0,
    completed_auctions: 0,
    cancelled_auctions: 0,
    total_bids: 0,
    highest_auction_value: 0,
  });

  const [currentTime, setCurrentTime] = useState(
    new Date().toLocaleTimeString()
  );

  useEffect(() => {
    fetchAnalytics();

    const timer = setInterval(() => {
      setCurrentTime(new Date().toLocaleTimeString());
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  const fetchAnalytics = async () => {
    try {
      const response = await getAnalytics();
      setAnalytics(response);
    } catch (error) {
      console.error(error);
    }
  };

  const today = new Date().toLocaleDateString();

  return (
    <div className="container mt-4">

      {/* Header */}

      <div className="card shadow-sm p-4 mb-4">
        <h2>👋 Welcome Back, Admin</h2>

        <p className="text-muted mb-4">
          Manage your Real-Time Auction Platform efficiently.
        </p>

        <div className="row">

          <div className="col-md-6">
            <h6>📅 Today's Date</h6>
            <h5>{today}</h5>
          </div>

          <div className="col-md-6 text-md-end">
            <h6>🕒 Current Time</h6>
            <h5>{currentTime}</h5>
          </div>

        </div>

      </div>

      {/* Statistics */}

      <div className="row">

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>📦 Total Auctions</h5>
            <h1>{analytics.total_auctions}</h1>
          </div>
        </div>

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>🟢 Active Auctions</h5>
            <h1>{analytics.active_auctions}</h1>
          </div>
        </div>

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>🏁 Completed Auctions</h5>
            <h1>{analytics.completed_auctions}</h1>
          </div>
        </div>

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>❌ Cancelled Auctions</h5>
            <h1>{analytics.cancelled_auctions}</h1>
          </div>
        </div>

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>🔨 Total Bids</h5>
            <h1>{analytics.total_bids}</h1>
          </div>
        </div>

        <div className="col-md-4 mb-4">
          <div className="card shadow-sm p-4 h-100">
            <h5>💰 Highest Auction Value</h5>
            <h2>₹ {analytics.highest_auction_value}</h2>
          </div>
        </div>

      </div>

      {/* Quick Actions */}

      <div className="card shadow-sm p-4 mt-3">

        <h4 className="mb-4">⚡ Quick Actions</h4>

        <div className="d-flex flex-wrap gap-3">

          <button
            className="btn btn-primary"
            onClick={() => navigate("/create-auction")}
          >
            ➕ Create Auction
          </button>

          <button
            className="btn btn-primary"
            onClick={() => navigate("/place-bid")}
          >
            🔨 Place Bid
          </button>

          <button
            className="btn btn-primary"
            onClick={() => navigate("/leaderboard")}
          >
            🏆 Leaderboard
          </button>

          <button
            className="btn btn-primary"
            onClick={() => navigate("/winner")}
          >
            👑 Winners
          </button>

        </div>

      </div>

      {/* Platform Overview */}

      <div className="card shadow-sm p-4 mt-4">

        <h4 className="mb-3">📊 Platform Overview</h4>

        <p>Active Auctions</p>
        <div className="progress mb-3">
          <div
            className="progress-bar bg-success"
            style={{
              width:
                analytics.total_auctions > 0
                  ? `${(analytics.active_auctions / analytics.total_auctions) * 100}%`
                  : "0%",
            }}
          />
        </div>

        <p>Completed Auctions</p>
        <div className="progress mb-3">
          <div
            className="progress-bar bg-info"
            style={{
              width:
                analytics.total_auctions > 0
                  ? `${(analytics.completed_auctions / analytics.total_auctions) * 100}%`
                  : "0%",
            }}
          />
        </div>

        <p>Cancelled Auctions</p>
        <div className="progress">
          <div
            className="progress-bar bg-danger"
            style={{
              width:
                analytics.total_auctions > 0
                  ? `${(analytics.cancelled_auctions / analytics.total_auctions) * 100}%`
                  : "0%",
            }}
          />
        </div>

      </div>

      {/* Recent Activity */}

      <div className="card shadow-sm p-4 mt-4 mb-5">

        <h4 className="mb-3">📌 Recent Activity</h4>

        <ul className="list-group">

          <li className="list-group-item">
            🟢 Platform Running Successfully
          </li>

          <li className="list-group-item">
            📦 Auctions are available for bidding.
          </li>

          <li className="list-group-item">
            🔨 Users can place bids in real time.
          </li>

          <li className="list-group-item">
            🏆 Winners will be displayed after auction completion.
          </li>

        </ul>

      </div>

    </div>
  );
}

export default Dashboard;