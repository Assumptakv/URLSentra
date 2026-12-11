"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { supabase } from "../../lib/supabase";
import {
  ShieldCheck,
  ShieldAlert,
  Search,
  LogOut,
  Link as LinkIcon,
  Clock,
  User,
  CheckCircle2,
} from "lucide-react";

interface DetectionResult {
  message: string;
  url: string;
  prediction: "Phishing" | "Legitimate";
  label: number;
  phishing_probability: number;
}

export default function Dashboard() {
  const router = useRouter();

  const [userEmail, setUserEmail] = useState("");
  const [fullName, setFullName] = useState("");
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(true);
  const [checking, setChecking] = useState(false);
  const [message, setMessage] = useState("");
  const [result, setResult] = useState<DetectionResult | null>(null);

  const [stats, setStats] = useState({
    total: 0,
    safe: 0,
    threats: 0,
  });

  useEffect(() => {
    async function checkUser() {
      const { data, error } = await supabase.auth.getUser();

      if (error || !data.user) {
        router.replace("/");
        return;
      }

      setUserEmail(data.user.email ?? "");
      setFullName(
        data.user.user_metadata?.full_name || "URLSentra User"
      );
      setLoading(false);
    }

    checkUser();
  }, [router]);

  async function handleLogout() {
    const { error } = await supabase.auth.signOut();

    if (error) {
      setMessage("Unable to log out. Please try again.");
      return;
    }

    router.replace("/");
  }

  async function handleCheckUrl(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();

    setMessage("");
    setResult(null);

    const trimmedUrl = url.trim();

    let normalizedUrl: string;

    try {
      const parsedUrl = new URL(
        /^[a-zA-Z][a-zA-Z\d+.-]*:\/\//.test(trimmedUrl)
          ? trimmedUrl
          : `https://${trimmedUrl}`
      );

      if (!["http:", "https:"].includes(parsedUrl.protocol)) {
        throw new Error("Only HTTP and HTTPS website URLs are supported.");
      }

      if (!parsedUrl.hostname.includes(".")) {
        throw new Error("Please enter a valid website address.");
      }

      normalizedUrl = parsedUrl.toString();
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : "Please enter a valid website URL."
      );
      return;
    }

    setChecking(true);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL;

      if (!apiUrl) {
        throw new Error("The backend API address is not configured.");
      }

      const { data: { session }, error: sessionError } =
        await supabase.auth.getSession();

      if (sessionError || !session?.access_token) {
        router.replace("/");
        throw new Error("Your session has expired. Please log in again.");
      }

      const response = await fetch(
        `${apiUrl}/api/detector/check/`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${session.access_token}`,
          },
          body: JSON.stringify({
            url: normalizedUrl,
          }),
        }
      );

      if (!response.ok) {
        const errorData = await response.json().catch(() => null);

        throw new Error(
          errorData?.message ||
          errorData?.url?.[0] ||
          errorData?.detail ||
          "Unable to analyze this URL. Please try again."
        );
      }

      const data: DetectionResult = await response.json();

      setResult(data);
      setUrl(normalizedUrl);

      setStats((previous) => ({
        total: previous.total + 1,
        safe:
          previous.safe + (data.prediction === "Legitimate" ? 1 : 0),
        threats:
          previous.threats + (data.prediction === "Phishing" ? 1 : 0),
      }));
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : "An unexpected error occurred while checking the URL."
      );
    } finally {
      setChecking(false);
    }
  }

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-slate-950 text-white">
        <p className="text-slate-400">Loading your dashboard...</p>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <nav className="border-b border-slate-800 bg-slate-900">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600">
              <ShieldCheck size={23} />
            </div>
            <span className="text-2xl font-bold">URLSentra</span>
          </div>

          <button
            onClick={handleLogout}
            className="flex items-center gap-2 rounded-xl border border-slate-700 px-4 py-2 text-sm text-slate-300 transition hover:border-red-500 hover:text-red-400"
          >
            <LogOut size={17} />
            Log Out
          </button>
        </div>
      </nav>

      <div className="mx-auto max-w-7xl px-6 py-12">
        <section className="mb-10">
          <p className="text-sm font-medium text-blue-400">
            INTELLIGENT WEBSITE SECURITY
          </p>

          <h1 className="mt-3 text-3xl font-bold sm:text-4xl">
            Welcome, {fullName}!
          </h1>

          <p className="mt-3 text-slate-400">
            Protect yourself by checking suspicious website URLs before
            visiting them.
          </p>

          <div className="mt-4 flex items-center gap-2 text-sm text-slate-500">
            <User size={16} />
            {userEmail}
          </div>
        </section>

        <section className="mb-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-500/10 text-blue-400">
              <Search size={22} />
            </div>
            <p className="mt-5 text-sm text-slate-400">URL Checks</p>
            <h2 className="mt-1 text-3xl font-bold">{stats.total}</h2>
            <p className="mt-2 text-xs text-slate-500">Total URLs checked this session</p>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-green-500/10 text-green-400">
              <ShieldCheck size={22} />
            </div>
            <p className="mt-5 text-sm text-slate-400">Safe Websites</p>
            <h2 className="mt-1 text-3xl font-bold">{stats.safe}</h2>
            <p className="mt-2 text-xs text-slate-500">URLs classified as legitimate</p>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6 sm:col-span-2 lg:col-span-1">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-red-500/10 text-red-400">
              <ShieldAlert size={22} />
            </div>
            <p className="mt-5 text-sm text-slate-400">Threats Detected</p>
            <h2 className="mt-1 text-3xl font-bold">{stats.threats}</h2>
            <p className="mt-2 text-xs text-slate-500">Potential phishing websites</p>
          </div>
        </section>

        <section className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl sm:p-9">
          <div className="mb-7">
            <div className="flex items-center gap-3">
              <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-500/10 text-blue-400">
                <LinkIcon size={22} />
              </div>
              <h2 className="text-xl font-bold">Check a Website URL</h2>
            </div>

            <p className="mt-3 text-sm leading-6 text-slate-400">
              Enter a website address below. Our machine-learning model
              will analyze its URL features and predict whether it is
              potentially a phishing website.
            </p>
          </div>

          <form onSubmit={handleCheckUrl} className="space-y-4">
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-300">
                Website URL
              </label>

              <input
                type="text"
                value={url}
                onChange={(event) => setUrl(event.target.value)}
                placeholder="https://example.com"
                className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-4 text-white outline-none transition focus:border-blue-500"
                required
              />
            </div>

            <button
              type="submit"
              disabled={checking}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-blue-600 py-4 font-semibold transition hover:bg-blue-500 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto sm:px-8"
            >
              <Search size={19} />
              {checking ? "Analyzing URL..." : "Check URL"}
            </button>
          </form>

          {message && (
            <div className="mt-5 rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-sm leading-6 text-red-300">
              {message}
            </div>
          )}

          {result && (
            <div
              className={`mt-6 rounded-2xl border p-6 ${
                result.prediction === "Phishing"
                  ? "border-red-500/40 bg-red-500/10"
                  : "border-green-500/40 bg-green-500/10"
              }`}
            >
              <div className="flex items-center gap-3">
                {result.prediction === "Phishing" ? (
                  <ShieldAlert size={28} className="shrink-0 text-red-400" />
                ) : (
                  <CheckCircle2 size={28} className="shrink-0 text-green-400" />
                )}

                <div>
                  <p className="text-sm text-slate-400">Analysis result</p>
                  <h3
                    className={`text-xl font-bold ${
                      result.prediction === "Phishing"
                        ? "text-red-400"
                        : "text-green-400"
                    }`}
                  >
                    {result.prediction === "Phishing"
                      ? "Potential Phishing Website"
                      : "Legitimate Website"}
                  </h3>
                </div>
              </div>

              <div className="mt-5 space-y-3 text-sm">
                <div className="break-all">
                  <span className="text-slate-400">Analyzed URL: </span>
                  <span className="text-white">{result.url}</span>
                </div>

                <div className="flex justify-between gap-4">
                  <span className="text-slate-400">Prediction</span>
                  <span className="font-semibold text-white">
                    {result.prediction}
                  </span>
                </div>

                <div className="flex justify-between gap-4">
                  <span className="text-slate-400">Phishing probability</span>
                  <span className="font-semibold text-white">
                    {(result.phishing_probability * 100).toFixed(2)}%
                  </span>
                </div>
              </div>

              <p className="mt-5 border-t border-slate-700/60 pt-4 text-xs leading-5 text-slate-400">
                This probability is an estimate produced by the machine-learning
                model, not a guarantee. Always exercise caution when visiting
                unfamiliar websites.
              </p>
            </div>
          )}

          <div className="mt-8 flex items-start gap-3 rounded-xl border border-slate-800 bg-slate-950 p-4">
            <Clock size={19} className="mt-0.5 shrink-0 text-blue-400" />
            <p className="text-sm leading-6 text-slate-400">
              Your statistics currently count checks in this session.
              Permanent URL analysis history will be implemented later.
            </p>
          </div>
        </section>

        <footer className="mt-12 border-t border-slate-800 pt-6 text-center text-sm text-slate-500">
          &copy; 2026 URLSentra. Intelligent Website Security.
        </footer>
      </div>
    </main>
  );
}

