import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className="navbar navbar-dark bg-dark navbar-expand-lg">
      <div className="container">

        <Link className="navbar-brand" to="/dashboard">
          Auction Platform
        </Link>

        <div className="navbar-nav">

          <Link className="nav-link text-white" to="/dashboard">
            Dashboard
          </Link>

          <Link className="nav-link text-white" to="/auctions">
            Auctions
          </Link>

          <Link className="nav-link text-white" to="/create-auction">
            Create Auction
          </Link>

          <Link className="nav-link text-white" to="/place-bid">
            Place Bid
          </Link>

          <Link className="nav-link text-white" to="/leaderboard">
            Leaderboard
          </Link>

          <Link className="nav-link text-white" to="/notifications">
            Notifications
          </Link>

          <Link className="nav-link text-white" to="/history">
            History
          </Link>

          <Link className="nav-link text-white" to="/winner">
            Winner
          </Link>

        </div>

        <div className="d-flex align-items-center">

          <span className="text-white me-3">
            {user ? `Welcome, ${user.full_name}` : "Welcome"}
          </span>

          <button
            className="btn btn-outline-light btn-sm"
            onClick={handleLogout}
          >
            Logout
          </button>

        </div>
      </div>
    </nav>
  );
}

export default Navbar;