import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { registerUser } from "../../services/authService";

function Register() {

  const navigate = useNavigate();

  const [showPassword, setShowPassword] =
    useState(false);

  const [formData, setFormData] = useState({
    full_name: "",
    email: "",
    password: "",
  });

  const handleSubmit = async () => {
    try {

      await registerUser(formData);

      alert("Registration Successful");

      navigate("/");

    } catch (error) {

      console.error(error);

      alert("Registration Failed");

    }
  };

  return (
    <div
      className="d-flex justify-content-center align-items-center"
      style={{
        minHeight: "100vh",
        background: "#FFEFD9",
      }}
    >
      <div
        className="card shadow-lg p-5"
        style={{
          width: "450px",
          borderRadius: "20px",
          border: "none",
        }}
      >
        <div className="text-center mb-4">

          <h1>📝</h1>

          <h2 className="fw-bold">
            Create Account
          </h2>

          <p className="text-muted">
            Join Auction Platform
          </p>

        </div>

        <input
          type="text"
          className="form-control mb-3"
          placeholder="Full Name"
          value={formData.full_name}
          onChange={(e) =>
            setFormData({
              ...formData,
              full_name:
                e.target.value,
            })
          }
        />

        <input
          type="email"
          className="form-control mb-3"
          placeholder="Email"
          value={formData.email}
          onChange={(e) =>
            setFormData({
              ...formData,
              email: e.target.value,
            })
          }
        />

        <div className="input-group mb-4">

          <input
            type={
              showPassword
                ? "text"
                : "password"
            }
            className="form-control"
            placeholder="Password"
            value={formData.password}
            onChange={(e) =>
              setFormData({
                ...formData,
                password:
                  e.target.value,
              })
            }
          />

          <button
            className="btn btn-outline-secondary"
            onClick={() =>
              setShowPassword(
                !showPassword
              )
            }
          >
            {showPassword ? "🙈" : "👁"}
          </button>

        </div>

        <button
          className="btn w-100"
          style={{
            background: "#FF9E57",
            color: "white",
            fontWeight: "bold",
          }}
          onClick={handleSubmit}
        >
          Register
        </button>

        <hr />

        <p className="text-center">
          Already have an account?
        </p>

        <Link
          to="/"
          className="btn btn-outline-primary w-100"
        >
          Login
        </Link>

      </div>
    </div>
  );
}

export default Register;