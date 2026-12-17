import Link from "next/link";

export default function SiteFooter() {
  return (
    <footer className="mt-auto border-t border-slate-800 px-6 py-8 text-center text-sm text-slate-500">
      <p>&copy; 2026 URLSentra. Intelligent Website Security.</p>

      <div className="mt-4 flex flex-wrap justify-center gap-5">
        <Link href="/" className="transition-colors hover:text-blue-400">
          Home
        </Link>
        <Link href="/about" className="transition-colors hover:text-blue-400">
          About Us
        </Link>
        <Link href="/contact" className="transition-colors hover:text-blue-400">
          Contact Us
        </Link>
        <Link href="/login" className="transition-colors hover:text-blue-400">
          Log In
        </Link>
      </div>
    </footer>
  );
}