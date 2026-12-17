import Link from "next/link";
import SiteHeader from "../../components/SiteHeader";
import SiteFooter from "../../components/SiteFooter";
import {
  ShieldCheck,
  Target,
  Eye,
  BrainCircuit,
  Search,
  LockKeyhole,
  ArrowRight,
} from "lucide-react";

export default function AboutPage() {
  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="public" activePath="/about" />

      <section className="border-b border-slate-800 bg-gradient-to-br from-blue-950/50 to-slate-950 px-6 py-24 text-center">
        <div className="mx-auto max-w-3xl">
          <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-blue-500/10">
            <ShieldCheck size={38} className="text-blue-400" />
          </div>
          <p className="mt-7 text-sm font-semibold uppercase tracking-widest text-blue-400">
            About URLSentra
          </p>
          <h1 className="mt-4 text-4xl font-bold md:text-5xl">
            Making website security easier to understand
          </h1>
          <p className="mt-6 text-lg leading-8 text-slate-400">
            URLSentra is a machine-learning-based website phishing detection
            system designed to help users identify potentially suspicious
            website URLs and make more informed browsing decisions.
          </p>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-8 px-6 py-20 md:grid-cols-2">
        <div className="rounded-2xl border border-slate-800 bg-slate-900 p-8">
          <Target size={32} className="text-blue-400" />
          <h2 className="mt-5 text-2xl font-bold">Our Mission</h2>
          <p className="mt-4 leading-8 text-slate-400">
            To make phishing website detection more accessible by providing
            a straightforward tool that analyses website URLs and presents
            understandable results to users.
          </p>
        </div>

        <div className="rounded-2xl border border-slate-800 bg-slate-900 p-8">
          <Eye size={32} className="text-purple-400" />
          <h2 className="mt-5 text-2xl font-bold">Our Vision</h2>
          <p className="mt-4 leading-8 text-slate-400">
            To contribute to a safer digital environment where people are
            better informed about suspicious website links and potential
            online threats.
          </p>
        </div>
      </section>

      <section className="border-y border-slate-800 bg-slate-900/50 px-6 py-20">
        <div className="mx-auto max-w-7xl">
          <div className="max-w-2xl">
            <p className="text-sm font-semibold uppercase tracking-widest text-blue-400">
              Our Technology
            </p>
            <h2 className="mt-3 text-3xl font-bold">
              How URLSentra works
            </h2>
            <p className="mt-4 leading-7 text-slate-400">
              URLSentra uses machine learning to examine characteristics
              of submitted URLs and classify them into two categories.
            </p>
          </div>

          <div className="mt-10 grid gap-6 md:grid-cols-3">
            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-7">
              <Search size={30} className="text-blue-400" />
              <h3 className="mt-5 text-lg font-semibold">1. URL Submission</h3>
              <p className="mt-3 leading-7 text-slate-400">
                A registered user submits a website URL through the
                URLSentra dashboard for analysis.
              </p>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-7">
              <BrainCircuit size={30} className="text-purple-400" />
              <h3 className="mt-5 text-lg font-semibold">2. Machine Learning</h3>
              <p className="mt-3 leading-7 text-slate-400">
                The system extracts URL characteristics and evaluates
                them using its trained detection model.
              </p>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-7">
              <LockKeyhole size={30} className="text-green-400" />
              <h3 className="mt-5 text-lg font-semibold">3. Analysis Result</h3>
              <p className="mt-3 leading-7 text-slate-400">
                The system presents a Legitimate or Phishing prediction
                together with an estimated phishing probability.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-5xl px-6 py-20 text-center">
        <ShieldCheck size={38} className="mx-auto text-blue-400" />
        <h2 className="mt-5 text-3xl font-bold">Our Approach to Security</h2>
        <p className="mt-5 leading-8 text-slate-400">
          URLSentra is designed as a decision-support tool. Its machine
          learning predictions are estimates and cannot guarantee that
          a website is safe or malicious. Users should remain cautious
          when opening unfamiliar links and sharing personal information.
        </p>

        <Link href="/login" className="mt-8 inline-flex items-center gap-2 rounded-xl bg-blue-600 px-6 py-3 font-semibold hover:bg-blue-500">
          Try URLSentra <ArrowRight size={19} />
        </Link>
      </section>

      <SiteFooter />
    </main>
  );
}