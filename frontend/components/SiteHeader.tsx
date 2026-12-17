"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { supabase } from "../lib/supabase";

type SiteHeaderProps = {
  variant?: "public" | "authenticated";
  activePath?: string;
  onLogout?: () => void | Promise<void>;
};

export default function SiteHeader({
  variant = "public",
  activePath = "",
  onLogout,
}: SiteHeaderProps) {
  const router = useRouter();

  const publicLinks = [
    { label: "Home", href: "/" },
    { label: "About Us", href: "/about" },
    { label: "Contact Us", href: "/contact" },
  ];

  const userLinks = [
    { label: "Home", href: "/" },
    { label: "About Us", href: "/about" },
    { label: "Contact Us", href: "/contact" },
    { label: "Dashboard", href: "/dashboard" },
    { label: "URL History", href: "/history" },
    { label: "Profile", href: "/profile" },
    { label: "Feedback", href: "/feedback" },
  ];

  async function handleLogout() {
    const { error } = await supabase.auth.signOut();

    if (error) {
      alert("Unable to log out. Please try again.");
      return;
    }

    router.push("/login");
    router.refresh();
  }

  const links = variant === "authenticated" ? userLinks : publicLinks;

  return (
    <header className="border-b border-slate-800 bg-slate-900/80">
      <nav className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-5 px-6 py-5">
        <Link href="/" className="text-2xl font-bold tracking-tight text-white">
          <span className="text-blue-500">U</span> URLSentra
        </Link>

        <div className="flex flex-wrap items-center gap-4 text-sm text-slate-300">
          {links.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className={
                activePath === link.href
                  ? "font-semibold text-blue-400"
                  : "transition-colors hover:text-blue-400"
              }
            >
              {link.label}
            </Link>
          ))}

          {variant === "authenticated" ? (
            <button
              type="button"
              onClick={onLogout ?? handleLogout}
              className="rounded-lg border border-slate-700 px-4 py-2 transition-colors hover:border-red-500 hover:text-red-400"
            >
              Log Out
            </button>
          ) : (
            <>
              <Link
                href="/login"
                className="rounded-lg border border-slate-700 px-4 py-2 transition-colors hover:border-blue-500"
              >
                Log In
              </Link>
              <Link
                href="/login"
                className="rounded-lg bg-blue-600 px-4 py-2 font-semibold text-white transition-colors hover:bg-blue-500"
              >
                Get Started
              </Link>
            </>
          )}
        </div>
      </nav>
    </header>
  );
}