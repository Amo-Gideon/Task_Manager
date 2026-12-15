import { useState } from "react";
import axios from "axios";
import { loginUser, registerUser } from "../api/auth";

type AuthProps = {
  onLogin: (token: string) => void;
};

function Auth({ onLogin }: AuthProps) {
  const [isRegistering, setIsRegistering] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setLoading(true);

    try {
      if (isRegistering) {
        await registerUser({ email, password });
      }

      const response = await loginUser({ email, password });
      onLogin(response.access_token);
    } catch (err: unknown) {
      const detail = axios.isAxiosError<{ detail?: string }>(err)
        ? err.response?.data?.detail
        : undefined;
      setError(detail || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-950 p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md rounded-2xl bg-slate-900 p-8 shadow-xl"
      >
        <h1 className="mb-2 text-3xl font-bold text-white">
          {isRegistering ? "Create Account" : "Welcome Back"}
        </h1>

        <p className="mb-8 text-slate-400">
          {isRegistering
            ? "Create an account to manage your tasks."
            : "Sign in to continue to your Task Manager."}
        </p>

        <label className="mb-2 block text-sm text-slate-300">Email</label>
        <input
          type="email"
          required
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          className="mb-5 w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-purple-500"
          placeholder="you@example.com"
        />

        <label className="mb-2 block text-sm text-slate-300">Password</label>
        <input
          type="password"
          required
          minLength={8}
          value={password}
          onChange={(event) => setPassword(event.target.value)}
          className="mb-5 w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-purple-500"
          placeholder="At least 8 characters"
        />

        {error && (
          <p className="mb-4 rounded-lg bg-red-500/10 p-3 text-sm text-red-400">
            {error}
          </p>
        )}

        <button
          type="submit"
          disabled={loading}
          className="w-full rounded-lg bg-purple-600 py-3 font-semibold text-white hover:bg-purple-700 disabled:opacity-50"
        >
          {loading
            ? "Please wait..."
            : isRegistering
              ? "Create Account"
              : "Sign In"}
        </button>

        <p className="mt-6 text-center text-sm text-slate-400">
          {isRegistering
            ? "Already have an account?"
            : "Don't have an account?"}{" "}
          <button
            type="button"
            onClick={() => {
              setIsRegistering(!isRegistering);
              setError("");
            }}
            className="font-semibold text-purple-400 hover:text-purple-300"
          >
            {isRegistering ? "Sign In" : "Register"}
          </button>
        </p>
      </form>
    </div>
  );
}

export default Auth;
