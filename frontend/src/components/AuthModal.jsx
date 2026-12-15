import { useState } from "react";
import { Brain, Sparkles } from "lucide-react";
import { signInUser, signUpUser, demoLogin } from "../services/api";

export default function AuthModal({ onAuthenticated }) {
  const [isSignUp, setIsSignUp] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const res = isSignUp
        ? await signUpUser(name, email, password)
        : await signInUser(email, password);
      onAuthenticated(res.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleDemo = async () => {
    setError("");
    setLoading(true);
    try {
      const res = await demoLogin();
      onAuthenticated(res.user);
    } catch (err) {
      setError("Could not reach backend server. Ensure FastAPI is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-screen">
      <div className="auth-card">
        <div className="auth-header">
          <div className="logo-badge">
            <Brain size={24} />
          </div>
          <h1>NeuroShift</h1>
          <p>AI-Powered Behavioural Intelligence &amp; Habit Transformation</p>
        </div>

        <button
          type="button"
          className="demo-btn"
          onClick={handleDemo}
          disabled={loading}
        >
          <Sparkles size={16} />
          Launch Recruiter Demo (Instant Access)
        </button>

        <div className="divider"><span>or continue with email</span></div>

        <form onSubmit={handleSubmit} className="auth-form">
          {isSignUp && (
            <input
              type="text"
              placeholder="Full Name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          )}
          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <input
            type="password"
            placeholder="Password (min 6 chars)"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          {error && <p className="auth-error">{error}</p>}

          <button type="submit" className="primary-btn" disabled={loading}>
            {loading ? "Authenticating..." : isSignUp ? "Create Account" : "Sign In"}
          </button>
        </form>

        <button
          type="button"
          className="toggle-auth"
          onClick={() => {
            setIsSignUp(!isSignUp);
            setError("");
          }}
        >
          {isSignUp ? "Already have an account? Sign In" : "New to NeuroShift? Create Account"}
        </button>
      </div>
    </div>
  );
}