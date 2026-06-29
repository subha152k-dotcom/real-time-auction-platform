import { useEffect, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import {
  getAuctionById,
  updateAuction,
} from "../../services/auctionService";

function EditAuction() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();

  const auctionId = searchParams.get("id");

  const [formData, setFormData] = useState({
    title: "",
    description: "",
    category: "",
    starting_price: "",
    start_time: "",
    end_time: "",
    status: "",
  });

  useEffect(() => {
    loadAuction();
  }, []);

  const loadAuction = async () => {
    try {
      const response = await getAuctionById(auctionId);

      setFormData({
        title: response.title,
        description: response.description,
        category: response.category,
        starting_price: response.starting_price,
        start_time: response.start_time
          ? response.start_time.slice(0, 16)
          : "",
        end_time: response.end_time
          ? response.end_time.slice(0, 16)
          : "",
        status: response.status,
      });
    } catch (error) {
      console.error(error);
      alert("Failed to load auction");
    }
  };

  const handleSubmit = async () => {
    try {
      await updateAuction(auctionId, formData);

      alert("Auction Updated Successfully");

      navigate("/auctions");
    } catch (error) {
      console.error(error);
      alert("Update Failed");
    }
  };

  return (
    <div className="container mt-4">
      <h2>Edit Auction</h2>

      <input
        type="text"
        className="form-control mb-3"
        placeholder="Title"
        value={formData.title}
        onChange={(e) =>
          setFormData({
            ...formData,
            title: e.target.value,
          })
        }
      />

      <textarea
        className="form-control mb-3"
        placeholder="Description"
        value={formData.description}
        onChange={(e) =>
          setFormData({
            ...formData,
            description: e.target.value,
          })
        }
      />

      <input
        type="text"
        className="form-control mb-3"
        placeholder="Category"
        value={formData.category}
        onChange={(e) =>
          setFormData({
            ...formData,
            category: e.target.value,
          })
        }
      />

      <input
        type="number"
        className="form-control mb-3"
        placeholder="Starting Price"
        value={formData.starting_price}
        onChange={(e) =>
          setFormData({
            ...formData,
            starting_price: e.target.value,
          })
        }
      />

      <input
        type="datetime-local"
        className="form-control mb-3"
        value={formData.start_time}
        onChange={(e) =>
          setFormData({
            ...formData,
            start_time: e.target.value,
          })
        }
      />

      <input
        type="datetime-local"
        className="form-control mb-3"
        value={formData.end_time}
        onChange={(e) =>
          setFormData({
            ...formData,
            end_time: e.target.value,
          })
        }
      />

      <select
        className="form-control mb-3"
        value={formData.status}
        onChange={(e) =>
          setFormData({
            ...formData,
            status: e.target.value,
          })
        }
      >
        <option value="ACTIVE">ACTIVE</option>
        <option value="COMPLETED">COMPLETED</option>
        <option value="CANCELLED">CANCELLED</option>
      </select>

      <div className="d-flex gap-2">
        <button
          className="btn btn-success"
          onClick={handleSubmit}
        >
          Update Auction
        </button>

        <button
          className="btn btn-secondary"
          onClick={() => navigate("/auctions")}
        >
          Cancel
        </button>
      </div>
    </div>
  );
}

export default EditAuction;