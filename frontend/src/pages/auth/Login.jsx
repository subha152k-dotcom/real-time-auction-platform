import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { loginUser } from "../../services/authService";
import { useAuth } from "../../context/AuthContext";

function Login() {
  const navigate = useNavigate();
  const { setUser } = useAuth();

  const [showPassword, setShowPassword] = useState(false);

  const [formData, setFormData] = useState({
    email: "",
    password: "",
  });

  const handleSubmit = async () => {
    try {
      const response = await loginUser(formData);

      localStorage.setItem("token", response.access_token);

      setUser(response.user);

      alert("Login Successful");

      navigate("/dashboard");
    } catch (error) {
      console.error(error);
      alert("Login Failed");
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
          width: "430px",
          borderRadius: "20px",
          border: "none",
        }}
      >
        <div className="text-center mb-4">
          <h1>🔨</h1>

          <h2 className="fw-bold">
            Auction Platform
          </h2>

          <p className="text-muted">
            Welcome Back
          </p>
        </div>

        <input
          type="email"
          className="form-control mb-3"
          placeholder="Email Address"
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
                password: e.target.value,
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
          Login
        </button>

        <hr />

        <p className="text-center">
          Don't have an account?
        </p>

        <Link
          to="/register"
          className="btn btn-outline-success w-100"
        >
          Register
        </Link>
      </div>
    </div>
  );
}

export default Login;