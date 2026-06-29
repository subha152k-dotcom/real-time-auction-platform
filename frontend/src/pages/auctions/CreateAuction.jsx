import { useState } from "react";
import { createAuction } from "../../services/auctionService";

function CreateAuction() {
  const [formData, setFormData] = useState({
    title: "",
    description: "",
    category: "",
    starting_price: "",
    start_time: "",
    end_time: "",
  });

  const handleSubmit = async () => {
    try {
      const response = await createAuction(formData);

      console.log(response);

      alert("Auction Created Successfully");
    } catch (error) {
      console.error(error);
      alert("Auction Creation Failed");
    }
  };

  return (
    <div className="container mt-4">
      <h2>Create Auction</h2>

      <input
        type="text"
        placeholder="Title"
        className="form-control mb-3"
        value={formData.title}
        onChange={(e) =>
          setFormData({
            ...formData,
            title: e.target.value,
          })
        }
      />

      <textarea
        placeholder="Description"
        className="form-control mb-3"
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
        placeholder="Category"
        className="form-control mb-3"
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
        placeholder="Starting Price"
        className="form-control mb-3"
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

      <button
        className="btn btn-primary"
        onClick={handleSubmit}
      >
        Create Auction
      </button>
    </div>
  );
}

export default CreateAuction;