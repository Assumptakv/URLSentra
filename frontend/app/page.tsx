import Link from "next/link";
import SiteHeader from "../components/SiteHeader";
import SiteFooter from "../components/SiteFooter";

export default function Home() {
  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="public" activePath="/" />

      <section className="mx-auto grid max-w-7xl items-center gap-14 px-6 py-20 lg:grid-cols-2 lg:py-28">
        <div>
          <div className="mb-6 inline-flex rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-2 text-sm text-blue-300">
            Intelligent Website Security
          </div>
          <h1 className="text-4xl font-bold leading-tight sm:text-5xl lg:text-6xl">
            Browse smarter.
            <span className="block text-blue-400">Stay protected.</span>
          </h1>
          <p className="mt-6 max-w-xl text-lg leading-8 text-slate-400">
            URLSentra uses machine learning to analyze website URLs and identify potentially fraudulent and phishing websites. Make more informed decisions before visiting unfamiliar links.
          </p>
          <div className="mt-9 flex flex-wrap gap-4">
            <Link href="/login" className="rounded-lg bg-blue-600 px-7 py-3 font-semibold">Start Checking URLs</Link>
            <Link href="/about" className="rounded-lg border border-slate-700 px-7 py-3 font-semibold">Learn More</Link>
          </div>
          <div className="mt-12 grid max-w-lg grid-cols-2 gap-4">
            <div className="rounded-xl border border-slate-800 bg-slate-900 p-5">
              <p className="text-2xl font-bold text-blue-400">ML</p>
              <p className="mt-2 text-sm text-slate-400">Machine learning analysis</p>
            </div>
            <div className="rounded-xl border border-slate-800 bg-slate-900 p-5">
              <p className="text-2xl font-bold text-blue-400">URL</p>
              <p className="mt-2 text-sm text-slate-400">Website link assessment</p>
            </div>
          </div>
        </div>

        <div className="rounded-2xl border border-slate-800 bg-slate-900 p-7 shadow-2xl">
          <div className="mb-7 flex items-center justify-between">
            <div>
              <p className="text-sm text-slate-400">URLSentra Preview</p>
              <h2 className="mt-1 text-xl font-bold">Website Security Analysis</h2>
            </div>
            <span className="rounded-full bg-blue-500/10 px-3 py-1 text-xs text-blue-300">Preview</span>
          </div>
          <div className="rounded-lg border border-slate-700 bg-slate-950 px-4 py-4">
            <p className="text-xs text-slate-500">WEBSITE URL</p>
            <p className="mt-2 break-all text-sm text-slate-300">https://example.com</p>
          </div>
          <div className="mt-6 rounded-xl border border-blue-500/20 bg-blue-500/5 p-5">
            <p className="font-semibold text-blue-300">Illustrative Analysis</p>
            <p className="mt-2 text-xs text-slate-400">Example interface preview only</p>
            <p className="mt-4 text-sm leading-6 text-slate-400">
              Actual URL predictions are generated when you sign in and submit a website address for analysis.
            </p>
          </div>
          <Link href="/login" className="mt-6 block rounded-lg bg-blue-600 px-5 py-3 text-center font-semibold">
            Try URLSentra
          </Link>
        </div>
      </section>

      <section className="border-t border-slate-800 bg-slate-900/50 px-6 py-16">
        <div className="mx-auto max-w-7xl">
          <h2 className="text-center text-3xl font-bold">Why Use URLSentra?</h2>
          <p className="mx-auto mt-4 max-w-2xl text-center leading-7 text-slate-400">
            A practical approach to identifying suspicious website links.
          </p>
          <div className="mt-10 grid gap-6 md:grid-cols-3">
            <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
              <h3 className="text-lg font-semibold text-blue-400">URL Analysis</h3>
              <p className="mt-3 text-sm leading-7 text-slate-400">Examine website addresses using machine learning-based URL features.</p>
            </div>
            <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
              <h3 className="text-lg font-semibold text-blue-400">Threat Awareness</h3>
              <p className="mt-3 text-sm leading-7 text-slate-400">Receive predictions that help identify potentially dangerous links.</p>
            </div>
            <div className="rounded-xl border border-slate-800 bg-slate-900 p-6">
              <h3 className="text-lg font-semibold text-blue-400">Analysis History</h3>
              <p className="mt-3 text-sm leading-7 text-slate-400">Signed-in users can review their previously submitted URL checks.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="px-6 py-16 text-center">
        <h2 className="text-3xl font-bold">Take a smarter approach to web security.</h2>
        <p className="mx-auto mt-4 max-w-xl leading-7 text-slate-400">
          Create your account and start analyzing website URLs with URLSentra.
        </p>
        <Link href="/login" className="mt-7 inline-block rounded-lg bg-blue-600 px-8 py-3 font-semibold">
          Get Started
        </Link>
      </section>

      <SiteFooter />
    </main>
  );
}