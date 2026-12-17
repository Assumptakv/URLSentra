"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import SiteHeader from "../../components/SiteHeader";
import SiteFooter from "../../components/SiteFooter";
import { useRouter } from "next/navigation";
import {
  ShieldCheck,
  ShieldAlert,
  Clock,
  Search,
  ArrowLeft,
  History,
  RefreshCw,
  User,
} from "lucide-react";
import { supabase } from "../../lib/supabase";

interface HistoryRecord {
  id: string;
  url: string;
  prediction: "phishing" | "legitimate";
  model_name: string;
  phishing_probability: number;
  created_at: string;
}

export default function URLHistoryPage() {
  const router = useRouter();

  const [records, setRecords] = useState<HistoryRecord[]>([]);
  const [fullName, setFullName] = useState("");
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("all");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadHistory() {
    setLoading(true);
    setError("");

    try {
      const { data: userData, error: userError } =
        await supabase.auth.getUser();

      if (userError || !userData.user) {
        router.replace("/login");
        return;
      }

      setFullName(
        userData.user.user_metadata?.full_name || "URLSentra User"
      );

      const { data, error: historyError } = await supabase
        .from("url_checks")
        .select(
          "id, url, prediction, model_name, phishing_probability, created_at"
        )
        .eq("user_id", userData.user.id)
        .order("created_at", { ascending: false });

      if (historyError) {
        throw historyError;
      }

      setRecords((data || []) as HistoryRecord[]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to load your URL analysis history."
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadHistory();
  }, []);

  const filteredRecords = useMemo(() => {
    return records.filter((record) => {
      const matchesSearch = record.url
        .toLowerCase()
        .includes(search.toLowerCase());

      const matchesFilter =
        filter === "all" || record.prediction === filter;

      return matchesSearch && matchesFilter;
    });
  }, [records, search, filter]);

  function formatDate(date: string) {
    return new Intl.DateTimeFormat("en-GB", {
      timeZone: "Africa/Kigali",
      day: "2-digit",
      month: "short",
      year: "numeric",
    }).format(new Date(date));
  }

  function formatTime(date: string) {
    return new Intl.DateTimeFormat("en-GB", {
      timeZone: "Africa/Kigali",
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
      hour12: false,
    }).format(new Date(date));
  }

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-slate-950 text-white">
        <p className="text-slate-400">Loading your URL history...</p>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="authenticated" activePath="/history" />

      <div className="mx-auto max-w-7xl px-6 py-12">
        <section className="mb-10">
          <p className="text-sm font-medium text-blue-400">
            YOUR ACCOUNT
          </p>

          <h1 className="mt-3 flex items-center gap-3 text-3xl font-bold sm:text-4xl">
            <History className="text-blue-400" />
            URL Analysis History
          </h1>

          <p className="mt-3 text-slate-400">
            View and manage your previously analyzed website URLs.
          </p>

          <div className="mt-4 flex items-center gap-2 text-sm text-slate-500">
            <User size={16} />
            {fullName}
          </div>
        </section>

        <section className="mb-8 grid gap-5 sm:grid-cols-3">
          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <p className="text-sm text-slate-400">Total Checks</p>
            <h2 className="mt-2 text-3xl font-bold">{records.length}</h2>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <p className="text-sm text-slate-400">Legitimate URLs</p>
            <h2 className="mt-2 text-3xl font-bold text-green-400">
              {records.filter((r) => r.prediction === "legitimate").length}
            </h2>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <p className="text-sm text-slate-400">Potential Threats</p>
            <h2 className="mt-2 text-3xl font-bold text-red-400">
              {records.filter((r) => r.prediction === "phishing").length}
            </h2>
          </div>
        </section>

        <section className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl sm:p-8">
          <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 className="text-xl font-bold">Previous URL Checks</h2>
              <p className="mt-1 text-sm text-slate-400">
                Your most recent analyses appear first.
              </p>
            </div>

            <button
              onClick={loadHistory}
              className="flex items-center gap-2 rounded-xl border border-slate-700 px-4 py-2 text-sm text-slate-300 hover:border-blue-500 hover:text-white"
            >
              <RefreshCw size={16} />
              Refresh
            </button>
          </div>

          <div className="mb-6 grid gap-4 sm:grid-cols-2">
            <div className="relative">
              <Search
                size={18}
                className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500"
              />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search website URLs..."
                className="w-full rounded-xl border border-slate-700 bg-slate-950 py-3 pl-11 pr-4 text-white outline-none focus:border-blue-500"
              />
            </div>

            <select
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
              className="rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none focus:border-blue-500"
            >
              <option value="all">All predictions</option>
              <option value="legitimate">Legitimate only</option>
              <option value="phishing">Phishing only</option>
            </select>
          </div>

          {error && (
            <div className="mb-5 rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-sm text-red-300">
              {error}
            </div>
          )}

          {!loading && filteredRecords.length === 0 ? (
            <div className="rounded-2xl border border-dashed border-slate-700 py-14 text-center">
              <History size={36} className="mx-auto text-slate-600" />
              <h3 className="mt-4 text-lg font-semibold">
                {records.length === 0
                  ? "No URL checks yet"
                  : "No matching records"}
              </h3>
              <p className="mt-2 text-sm text-slate-400">
                {records.length === 0
                  ? "Your future URL analyses will appear here."
                  : "Try another search term or prediction filter."}
              </p>
              <Link
                href="/dashboard"
                className="mt-5 inline-flex rounded-xl bg-blue-600 px-5 py-3 text-sm font-semibold hover:bg-blue-500"
              >
                Check a Website
              </Link>
            </div>
          ) : (
            <div className="space-y-4">
              {filteredRecords.map((record) => {
                const isPhishing = record.prediction === "phishing";

                return (
                  <article
                    key={record.id}
                    className="rounded-2xl border border-slate-800 bg-slate-950 p-5"
                  >
                    <div className="flex flex-col justify-between gap-4 lg:flex-row lg:items-start">
                      <div className="min-w-0 flex-1">
                        <div className="flex items-center gap-2">
                          {isPhishing ? (
                            <ShieldAlert
                              size={20}
                              className="shrink-0 text-red-400"
                            />
                          ) : (
                            <ShieldCheck
                              size={20}
                              className="shrink-0 text-green-400"
                            />
                          )}

                          <span
                            className={`text-sm font-semibold ${
                              isPhishing
                                ? "text-red-400"
                                : "text-green-400"
                            }`}
                          >
                            {isPhishing
                              ? "Potential Phishing"
                              : "Legitimate"}
                          </span>
                        </div>

                        <p className="mt-3 break-all text-sm text-white">
                          {record.url}
                        </p>
                      </div>

                      <div
                        className={`shrink-0 rounded-lg px-3 py-2 text-sm font-semibold ${
                          isPhishing
                            ? "bg-red-500/10 text-red-400"
                            : "bg-green-500/10 text-green-400"
                        }`}
                      >
                        {(Number(record.phishing_probability) * 100).toFixed(2)}%
                        <span className="ml-1 text-xs font-normal">
                          phishing probability
                        </span>
                      </div>
                    </div>

                    <div className="mt-5 grid gap-3 border-t border-slate-800 pt-4 text-sm sm:grid-cols-3">
                      <div>
                        <p className="text-xs text-slate-500">Date checked</p>
                        <p className="mt-1 text-slate-300">
                          {formatDate(record.created_at)}
                        </p>
                      </div>

                      <div>
                        <p className="text-xs text-slate-500">Time checked (CAT)</p>
                        <p className="mt-1 flex items-center gap-2 text-slate-300">
                          <Clock size={14} />
                          {formatTime(record.created_at)}
                        </p>
                      </div>

                      <div>
                        <p className="text-xs text-slate-500">Model version</p>
                        <p className="mt-1 text-slate-300">
                          {record.model_name}
                        </p>
                      </div>
                    </div>
                  </article>
                );
              })}
            </div>
          )}

          <p className="mt-6 text-xs text-slate-500">
            All dates and times are displayed in Rwanda local time (CAT, UTC+2).
            Probability values are model estimates, not guarantees.
          </p>
        </section>

        <SiteFooter />
      </div>
    </main>
  );
}

