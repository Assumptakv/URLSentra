"use client";

import { useState } from "react";
import Link from "next/link";
import SiteHeader from "../../components/SiteHeader";
import SiteFooter from "../../components/SiteFooter";
import {
  ShieldCheck,
  Mail,
  MessageSquare,
  Send,
  CheckCircle,
  AlertCircle,
  ArrowLeft,
} from "lucide-react";
import { supabase } from "../../lib/supabase";

export default function ContactPage() {
  const [form, setForm] = useState({
    name: "",
    email: "",
    subject: "",
    message: "",
  });

  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState("");
  const [error, setError] = useState("");

  function handleChange(
    e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>
  ) {
    setForm({ ...form, [e.target.name]: e.target.value });
    setSuccess("");
    setError("");
  }

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    setSuccess("");
    setError("");

    try {
      const { error: insertError } = await supabase
        .from("contact_messages")
        .insert({
          name: form.name.trim(),
          email: form.email.trim(),
          subject: form.subject.trim(),
          message: form.message.trim(),
        });

      if (insertError) {
        throw insertError;
      }

      setSuccess("Your message has been submitted successfully. Thank you for contacting URLSentra!");
      setForm({
        name: "",
        email: "",
        subject: "",
        message: "",
      });
    } catch (err) {
      console.error("Contact form error:", err);
      setError("We could not submit your message. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="public" activePath="/contact" />

      <section className="px-6 py-20">
        <div className="mx-auto max-w-5xl">
          <div className="mb-12 text-center">
            <p className="text-sm font-semibold uppercase tracking-widest text-blue-400">
              Get in touch
            </p>
            <h1 className="mt-4 text-4xl font-bold md:text-5xl">
              Contact URLSentra
            </h1>
            <p className="mx-auto mt-5 max-w-2xl leading-7 text-slate-400">
              Have a question, suggestion, or need assistance? Send us a
              message. We would be happy to hear from you.
            </p>
          </div>

          <div className="grid gap-10 md:grid-cols-5">
            <div className="space-y-6 md:col-span-2">
              <div className="rounded-2xl border border-slate-800 bg-slate-900 p-7">
                <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-xl bg-blue-500/10">
                  <MessageSquare className="text-blue-400" size={25} />
                </div>
                <h2 className="text-xl font-semibold">We value your feedback</h2>
                <p className="mt-3 leading-7 text-slate-400">
                  Your questions and suggestions help us improve URLSentra
                  and make website security easier to understand.
                </p>
              </div>

              <div className="rounded-2xl border border-slate-800 bg-slate-900 p-7">
                <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-xl bg-blue-500/10">
                  <Mail className="text-blue-400" size={25} />
                </div>
                <h2 className="text-xl font-semibold">Send us a message</h2>
                <p className="mt-3 leading-7 text-slate-400">
                  Complete the contact form and your message will be securely
                  submitted to our contact message database.
                </p>
              </div>

              <Link href="/" className="inline-flex items-center gap-2 text-sm text-blue-400 hover:text-blue-300">
                <ArrowLeft size={16} />
                Back to Home
              </Link>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-900 p-7 md:col-span-3">
              <h2 className="mb-6 text-2xl font-semibold">Send a Message</h2>

              {success && (
                <div role="status" className="mb-6 flex gap-3 rounded-lg border border-green-800 bg-green-950/40 p-4 text-sm text-green-300">
                  <CheckCircle size={20} className="shrink-0" />
                  {success}
                </div>
              )}

              {error && (
                <div role="alert" className="mb-6 flex gap-3 rounded-lg border border-red-800 bg-red-950/40 p-4 text-sm text-red-300">
                  <AlertCircle size={20} className="shrink-0" />
                  {error}
                </div>
              )}

              <form onSubmit={handleSubmit} className="space-y-5">
                <div>
                  <label htmlFor="name" className="mb-2 block text-sm font-medium text-slate-300">
                    Full Name
                  </label>
                  <input
                    id="name"
                    name="name"
                    type="text"
                    required
                    minLength={2}
                    maxLength={100}
                    value={form.name}
                    onChange={handleChange}
                    placeholder="Enter your full name"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                  />
                </div>

                <div>
                  <label htmlFor="email" className="mb-2 block text-sm font-medium text-slate-300">
                    Email Address
                  </label>
                  <input
                    id="email"
                    name="email"
                    type="email"
                    required
                    maxLength={254}
                    value={form.email}
                    onChange={handleChange}
                    placeholder="Enter your email address"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                  />
                </div>

                <div>
                  <label htmlFor="subject" className="mb-2 block text-sm font-medium text-slate-300">
                    Subject
                  </label>
                  <input
                    id="subject"
                    name="subject"
                    type="text"
                    required
                    minLength={3}
                    maxLength={150}
                    value={form.subject}
                    onChange={handleChange}
                    placeholder="What is your message about?"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                  />
                </div>

                <div>
                  <label htmlFor="message" className="mb-2 block text-sm font-medium text-slate-300">
                    Your Message
                  </label>
                  <textarea
                    id="message"
                    name="message"
                    required
                    minLength={10}
                    maxLength={3000}
                    rows={6}
                    value={form.message}
                    onChange={handleChange}
                    placeholder="Write your message here..."
                    className="w-full resize-y rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                  />
                  <p className="mt-2 text-right text-xs text-slate-500">
                    {form.message.length}/3000 characters
                  </p>
                </div>

                <button
                  type="submit"
                  disabled={loading}
                  className="flex w-full items-center justify-center gap-2 rounded-lg bg-blue-600 px-5 py-3 font-semibold text-white transition hover:bg-blue-500 disabled:cursor-not-allowed disabled:opacity-60"
                >
                  <Send size={18} />
                  {loading ? "Sending Message..." : "Submit Message"}
                </button>
              </form>
            </div>
          </div>
        </div>
      </section>

      <SiteFooter />
    </main>
  );
}