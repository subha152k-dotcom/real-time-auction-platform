import { useEffect, useState } from "react";
import { getNotifications } from "../../services/notificationService";
import { markAsRead } from "../../services/notificationReadService";

function Notifications() {
  const [notifications, setNotifications] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    fetchNotifications();
  }, []);

  const fetchNotifications = async () => {
    try {
      const response = await getNotifications();
      setNotifications(response);
    } catch (error) {
      console.error(error);
    }
  };

  const handleRead = async (id) => {
    try {
      await markAsRead(id);
      fetchNotifications();
    } catch (error) {
      console.error(error);
      alert("Failed to mark notification as read");
    }
  };

  const filteredNotifications = notifications.filter(
    (item) =>
      item.title
        .toLowerCase()
        .includes(search.toLowerCase()) ||
      item.message
        .toLowerCase()
        .includes(search.toLowerCase())
  );

  const total = notifications.length;
  const read = notifications.filter(
    (item) => item.is_read
  ).length;
  const unread = total - read;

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
        <h1>🔔 Notifications</h1>

        <p className="text-muted mb-0">
          Stay updated with your latest auction activities.
        </p>
      </div>

      {/* Summary */}

      <div className="row mb-4">

        <div className="col-md-4 mb-3">

          <div
            className="card border-0 shadow text-center h-100"
            style={{
              background: "#EAF8EE",
              borderRadius: "18px",
            }}
          >
            <div className="card-body">
              <h2>📬</h2>
              <h5>Total</h5>
              <h2>{total}</h2>
            </div>
          </div>

        </div>

        <div className="col-md-4 mb-3">

          <div
            className="card border-0 shadow text-center h-100"
            style={{
              background: "#FFF8F3",
              borderRadius: "18px",
            }}
          >
            <div className="card-body">
              <h2>✅</h2>
              <h5>Read</h5>
              <h2>{read}</h2>
            </div>
          </div>

        </div>

        <div className="col-md-4 mb-3">

          <div
            className="card border-0 shadow text-center h-100"
            style={{
              background: "#FFE6E6",
              borderRadius: "18px",
            }}
          >
            <div className="card-body">
              <h2>🟢</h2>
              <h5>Unread</h5>
              <h2>{unread}</h2>
            </div>
          </div>

        </div>

      </div>

      {/* Search */}

      <div className="card border-0 shadow mb-4">
        <div className="card-body">

          <input
            type="text"
            className="form-control"
            placeholder="🔍 Search Notifications..."
            value={search}
            onChange={(e) =>
              setSearch(e.target.value)
            }
          />

        </div>
      </div>

      {/* Empty */}

      {filteredNotifications.length === 0 && (

        <div
          className="card border-0 shadow text-center p-5"
          style={{
            background: "#FFF8F3",
            borderRadius: "20px",
          }}
        >
          <h1>🔔</h1>

          <h3>No Notifications</h3>

          <p className="text-muted">
            You're all caught up!
          </p>

        </div>

      )}

      {/* Notification Cards */}

      {filteredNotifications.map((item) => (

        <div
          key={item.id}
          className="card border-0 shadow mb-3"
          style={{
            borderRadius: "18px",
            background: item.is_read
              ? "#F8F9FA"
              : "#EAF8EE",
          }}
        >

          <div className="card-body">

            <div className="d-flex justify-content-between align-items-center">

              <div>

                <h5 className="fw-bold">
                  🔔 {item.title}
                </h5>

                <p className="mb-2">
                  {item.message}
                </p>

              </div>

              <span
                className={`badge ${
                  item.is_read
                    ? "bg-secondary"
                    : "bg-success"
                }`}
              >
                {item.is_read
                  ? "Read"
                  : "New"}
              </span>

            </div>

            <hr />

            <div className="d-flex justify-content-between align-items-center">

              <small className="text-muted">
                🕒{" "}
                {new Date(
                  item.created_at
                ).toLocaleString()}
              </small>

              {!item.is_read && (

                <button
                  className="btn"
                  style={{
                    background: "#FF9E57",
                    color: "white",
                  }}
                  onClick={() =>
                    handleRead(item.id)
                  }
                >
                  ✓ Mark as Read
                </button>

              )}

            </div>

          </div>

        </div>

      ))}

    </div>
  );
}

export default Notifications;