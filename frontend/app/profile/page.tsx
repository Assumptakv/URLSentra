"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import SiteHeader from "../../components/SiteHeader";
import SiteFooter from "../../components/SiteFooter";
import { supabase } from "../../lib/supabase";
import {
  ShieldCheck,
  User,
  Mail,
  Calendar,
  Fingerprint,
  LayoutDashboard,
  History,
  LogOut,
  ArrowLeft,
  Shield,
} from "lucide-react";

export default function ProfilePage() {
  const router = useRouter();

  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [userId, setUserId] = useState("");
  const [createdAt, setCreatedAt] = useState("");
  const [loading, setLoading] = useState(true);
  const [loggingOut, setLoggingOut] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadProfile() {
      const { data, error } = await supabase.auth.getUser();

      if (error || !data.user) {
        router.replace("/login");
        return;
      }

      const user = data.user;

      setFullName(
        user.user_metadata?.full_name || "URLSentra User"
      );
      setEmail(user.email ?? "");
      setUserId(user.id);
      setCreatedAt(user.created_at);
      setLoading(false);
    }

    loadProfile();
  }, [router]);

  async function handleLogout() {
    setLoggingOut(true);
    setError("");

    const { error } = await supabase.auth.signOut();

    if (error) {
      setError("Unable to log out. Please try again.");
      setLoggingOut(false);
      return;
    }

    router.replace("/login");
  }

  if (loading) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-slate-950 text-white">
        <p className="text-slate-400">Loading your profile...</p>
      </main>
    );
  }

  const initials = fullName
    .split(" ")
    .filter(Boolean)
    .map((part) => part[0])
    .slice(0, 2)
    .join("")
    .toUpperCase();

  const accountDate = createdAt
    ? new Date(createdAt).toLocaleDateString("en-GB", {
        day: "2-digit",
        month: "long",
        year: "numeric",
        timeZone: "Africa/Kigali",
      })
    : "Not available";

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="authenticated" activePath="/profile" onLogout={handleLogout} />

      <section className="mx-auto max-w-5xl px-6 py-14">
        <Link
          href="/dashboard"
          className="mb-8 inline-flex items-center gap-2 text-sm text-slate-400 hover:text-blue-400"
        >
          <ArrowLeft size={16} />
          Back to Dashboard
        </Link>

        <div className="mb-10">
          <p className="text-sm font-semibold uppercase tracking-widest text-blue-400">
            Your Account
          </p>
          <h1 className="mt-3 text-4xl font-bold">My Profile</h1>
          <p className="mt-3 text-slate-400">
            View your personal information and account details.
          </p>
        </div>

        <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900">
          <div className="border-b border-slate-800 bg-gradient-to-r from-blue-950 to-slate-900 px-8 py-10">
            <div className="flex flex-col items-center gap-5 sm:flex-row">
              <div className="flex h-24 w-24 items-center justify-center rounded-full border-4 border-blue-400/30 bg-blue-600 text-3xl font-bold text-white">
                {initials || "U"}
              </div>

              <div className="text-center sm:text-left">
                <h2 className="text-2xl font-bold">{fullName}</h2>
                <p className="mt-2 text-slate-400">{email}</p>
                <div className="mt-3 inline-flex items-center gap-2 rounded-full border border-green-800 bg-green-950/40 px-3 py-1 text-xs font-medium text-green-400">
                  <Shield size={14} />
                  Authenticated Account
                </div>
              </div>
            </div>
          </div>

          <div className="p-8">
            <h3 className="mb-6 text-xl font-semibold">
              Personal Information
            </h3>

            <div className="grid gap-5 md:grid-cols-2">
              <div className="rounded-xl border border-slate-800 bg-slate-950 p-5">
                <div className="mb-3 flex items-center gap-3 text-blue-400">
                  <User size={20} />
                  <span className="text-sm font-medium">Full Name</span>
                </div>
                <p className="break-words font-semibold">{fullName}</p>
              </div>

              <div className="rounded-xl border border-slate-800 bg-slate-950 p-5">
                <div className="mb-3 flex items-center gap-3 text-blue-400">
                  <Mail size={20} />
                  <span className="text-sm font-medium">Email Address</span>
                </div>
                <p className="break-all font-semibold">{email}</p>
              </div>

              <div className="rounded-xl border border-slate-800 bg-slate-950 p-5">
                <div className="mb-3 flex items-center gap-3 text-blue-400">
                  <Calendar size={20} />
                  <span className="text-sm font-medium">Account Created</span>
                </div>
                <p className="font-semibold">{accountDate}</p>
              </div>

              <div className="rounded-xl border border-slate-800 bg-slate-950 p-5">
                <div className="mb-3 flex items-center gap-3 text-blue-400">
                  <Fingerprint size={20} />
                  <span className="text-sm font-medium">User ID</span>
                </div>
                <p className="break-all text-sm font-medium text-slate-300">
                  {userId}
                </p>
              </div>
            </div>

            {error && (
              <p role="alert" className="mt-6 rounded-lg border border-red-800 bg-red-950/40 p-4 text-sm text-red-300">
                {error}
              </p>
            )}

            <div className="mt-8 flex flex-wrap gap-3 border-t border-slate-800 pt-7">
              <Link
                href="/dashboard"
                className="inline-flex items-center gap-2 rounded-lg bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-500"
              >
                <LayoutDashboard size={17} />
                Go to Dashboard
              </Link>

              <Link
                href="/history"
                className="inline-flex items-center gap-2 rounded-lg border border-slate-700 px-5 py-3 text-sm font-semibold text-slate-300 hover:bg-slate-800"
              >
                <History size={17} />
                View URL History
              </Link>
            </div>
          </div>
        </div>
      </section>

      <SiteFooter />
    </main>
  );
}