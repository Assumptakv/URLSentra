"use client";

import { useEffect, useState } from "react";
import SiteHeader from "../../components/SiteHeader";
import SiteFooter from "../../components/SiteFooter";
import { useRouter } from "next/navigation";
import { supabase } from "../../lib/supabase";

export default function FeedbackPage() {
  const router = useRouter();

  const [userId, setUserId] = useState("");
  const [rating, setRating] = useState(5);
  const [sentiment, setSentiment] = useState("Positive");
  const [feedback, setFeedback] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadUser() {
      const { data, error } = await supabase.auth.getUser();

      if (error || !data.user) {
        router.replace("/login");
        return;
      }

      setUserId(data.user.id);
    }

    loadUser();
  }, [router]);

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setMessage("");
    setError("");

    if (feedback.trim().length < 10) {
      setError("Please enter at least 10 characters.");
      return;
    }

    if (!userId) {
      setError("Your account could not be verified. Please log in again.");
      return;
    }

    setLoading(true);

    const { error: submitError } = await supabase
      .from("user_feedback")
      .insert({
        user_id: userId,
        rating,
        sentiment,
        feedback: feedback.trim(),
      });

    setLoading(false);

    if (submitError) {
      setError(submitError.message);
      return;
    }

    setMessage("Thank you! Your feedback has been submitted successfully.");
    setRating(5);
    setSentiment("Positive");
    setFeedback("");
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <SiteHeader variant="authenticated" activePath="/feedback" />

      <section className="mx-auto max-w-3xl px-6 py-16">
        <div className="mb-8">
          <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-cyan-400">
            User Experience
          </p>
          <h1 className="text-4xl font-bold">Share Your Feedback</h1>
          <p className="mt-4 leading-7 text-slate-400">
            Tell us about your experience using URLSentra. Your opinions
            will help us improve the platform and its phishing detection service.
          </p>
        </div>

        <form
          onSubmit={handleSubmit}
          className="space-y-7 rounded-2xl border border-slate-800 bg-slate-900 p-8 shadow-xl"
        >
          <div>
            <label className="mb-3 block font-semibold">
              How would you rate URLSentra?
            </label>
            <div className="flex gap-3">
              {[1, 2, 3, 4, 5].map((number) => (
                <button
                  key={number}
                  type="button"
                  onClick={() => setRating(number)}
                  aria-label={`Rate ${number} out of 5`}
                  className={`rounded-lg border px-5 py-3 text-lg font-bold transition ${
                    rating === number
                      ? "border-cyan-400 bg-cyan-500 text-slate-950"
                      : "border-slate-700 bg-slate-800 text-slate-300 hover:border-cyan-400"
                  }`}
                >
                  {number}
                </button>
              ))}
            </div>
            <p className="mt-2 text-sm text-slate-400">
              Selected rating: {rating} out of 5
            </p>
          </div>

          <div>
            <label htmlFor="sentiment" className="mb-2 block font-semibold">
              How would you describe your experience?
            </label>
            <select
              id="sentiment"
              value={sentiment}
              onChange={(e) => setSentiment(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none focus:border-cyan-400"
            >
              <option value="Positive">Positive</option>
              <option value="Neutral">Neutral</option>
              <option value="Negative">Negative</option>
            </select>
          </div>

          <div>
            <label htmlFor="feedback" className="mb-2 block font-semibold">
              Your feedback
            </label>
            <textarea
              id="feedback"
              value={feedback}
              onChange={(e) => setFeedback(e.target.value)}
              minLength={10}
              maxLength={2000}
              rows={6}
              required
              placeholder="Tell us what you liked, what needs improvement, or any problems you experienced..."
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white outline-none placeholder:text-slate-500 focus:border-cyan-400"
            />
            <p className="mt-2 text-right text-xs text-slate-500">
              {feedback.length}/2000 characters
            </p>
          </div>

          {error && (
            <p className="rounded-lg border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-300">
              {error}
            </p>
          )}

          {message && (
            <p className="rounded-lg border border-green-500/30 bg-green-500/10 p-3 text-sm text-green-300">
              {message}
            </p>
          )}

          <button
            type="submit"
            disabled={loading || !userId}
            className="w-full rounded-lg bg-cyan-500 px-6 py-3 font-bold text-slate-950 transition hover:bg-cyan-400 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Submitting..." : "Submit Feedback"}
          </button>
        </form>
      </section>
      <SiteFooter />
    </main>
  );
}