import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  getAllAuctions,
  deleteAuction,
} from "../../services/auctionService";
import { searchAuctions } from "../../services/searchService";

function AuctionList() {
  const navigate = useNavigate();

  const [auctions, setAuctions] = useState([]);

  const [searchData, setSearchData] = useState({
    title: "",
    category: "",
    status: "",
    min_price: "",
    max_price: "",
  });

  useEffect(() => {
    fetchAuctions();
  }, []);

  const fetchAuctions = async () => {
    try {
      const response = await getAllAuctions();
      setAuctions(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const handleSearch = async () => {
    try {
      const response = await searchAuctions(searchData);
      setAuctions(response);
    } catch (error) {
      console.error(error);
      alert("Search Failed");
    }
  };

  const handleDelete = async (auctionId) => {
    const confirmDelete = window.confirm(
      "Are you sure you want to delete this auction?"
    );

    if (!confirmDelete) return;

    try {
      await deleteAuction(auctionId);
      alert("Auction Deleted Successfully");
      fetchAuctions();
    } catch (error) {
      console.error(error);
      alert("Delete Failed");
    }
  };

  return (
    <div className="container py-4">

      <h2 className="fw-bold mb-4">Auctions</h2>

      {/* Search Section */}

      <div className="card shadow-sm border-0 mb-5">
        <div className="card-body">

          <h5 className="mb-3">Search Auctions</h5>

          <div className="row">

            <div className="col-md-6 mb-3">
              <input
                type="text"
                placeholder="Search Title"
                className="form-control"
                value={searchData.title}
                onChange={(e) =>
                  setSearchData({
                    ...searchData,
                    title: e.target.value,
                  })
                }
              />
            </div>

            <div className="col-md-6 mb-3">
              <input
                type="text"
                placeholder="Category"
                className="form-control"
                value={searchData.category}
                onChange={(e) =>
                  setSearchData({
                    ...searchData,
                    category: e.target.value,
                  })
                }
              />
            </div>

            <div className="col-md-4 mb-3">
              <select
                className="form-control"
                value={searchData.status}
                onChange={(e) =>
                  setSearchData({
                    ...searchData,
                    status: e.target.value,
                  })
                }
              >
                <option value="">All Status</option>
                <option value="ACTIVE">ACTIVE</option>
                <option value="COMPLETED">COMPLETED</option>
                <option value="CANCELLED">CANCELLED</option>
              </select>
            </div>

            <div className="col-md-4 mb-3">
              <input
                type="number"
                placeholder="Minimum Price"
                className="form-control"
                value={searchData.min_price}
                onChange={(e) =>
                  setSearchData({
                    ...searchData,
                    min_price: e.target.value,
                  })
                }
              />
            </div>

            <div className="col-md-4 mb-3">
              <input
                type="number"
                placeholder="Maximum Price"
                className="form-control"
                value={searchData.max_price}
                onChange={(e) =>
                  setSearchData({
                    ...searchData,
                    max_price: e.target.value,
                  })
                }
              />
            </div>

          </div>

          <div className="d-flex gap-2">

            <button
              className="btn btn-primary"
              onClick={handleSearch}
            >
              Search
            </button>

            <button
              className="btn btn-outline-secondary"
              onClick={fetchAuctions}
            >
              Reset
            </button>

          </div>

        </div>
      </div>

      {/* Auction Cards */}

      {auctions.length === 0 ? (
        <div className="alert alert-warning">
          No Auctions Found
        </div>
      ) : (
        <div className="row">

          {auctions.map((auction) => (

            <div
              key={auction.id}
              className="col-lg-4 col-md-6 mb-4"
            >

              <div
                className="card shadow-sm h-100 border-0"
                style={{
                  borderRadius: "15px",
                }}
              >

                <div className="card-body d-flex flex-column">

                  <h4 className="fw-bold">
                    {auction.title}
                  </h4>

                  <p className="text-muted">
                    {auction.description}
                  </p>

                  <hr />

                  <p>
                    <strong>Category :</strong>{" "}
                    {auction.category}
                  </p>

                  <h3 className="text-primary fw-bold">
                    ₹{auction.current_price}
                  </h3>

                  <small className="text-muted mb-3">
                    Current Price
                  </small>

                  <div className="mb-3">

                    {auction.status === "ACTIVE" && (
                      <span className="badge bg-success">
                        ACTIVE
                      </span>
                    )}

                    {auction.status === "COMPLETED" && (
                      <span className="badge bg-warning text-dark">
                        COMPLETED
                      </span>
                    )}

                    {auction.status === "CANCELLED" && (
                      <span className="badge bg-danger">
                        CANCELLED
                      </span>
                    )}

                  </div>

                  <div className="mt-auto">

  <div className="d-flex gap-2">

    <button
      className="btn btn-primary btn-sm flex-fill"
      onClick={() =>
        navigate(
          `/auction-details?id=${auction.id}`
        )
      }
    >
      View
    </button>

    <button
      className="btn btn-warning btn-sm flex-fill"
      onClick={() =>
        navigate(
          `/edit-auction?id=${auction.id}`
        )
      }
    >
      Edit
    </button>

    <button
      className="btn btn-danger btn-sm flex-fill"
      onClick={() =>
        handleDelete(auction.id)
      }
    >
      Delete
    </button>

  </div>

</div>

                  </div>

                </div>

              </div>

            

          ))}

        </div>
      )}

    </div>
  );
}

export default AuctionList;