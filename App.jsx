import React, { useState } from "react";

export default function App() {
  const [formData, setFormData] = useState({
    name: "",
    date: "",
    time: "19:00",
    guests: 2,
    occasion: "Birthday",
  });

  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState("");

  function handleChange(e) {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!formData.name.trim() || !formData.date) {
      setError("Please enter your name and select a booking date.");
      return;
    }
    setError("");
    setSubmitted(true);
  }

  return (
    <main>
      <header>
        <h1>Little Lemon Restaurant</h1>
      </header>

      <section aria-labelledby="booking-heading">
        <h2 id="booking-heading">Reserve a Table - Little Lemon</h2>

        {error && <p role="alert">{error}</p>}

        {submitted ? (
          <div>
            <p>Booking confirmed for {formData.name}!</p>
            <p>
              Date: {formData.date} at {formData.time} ({formData.guests} guests)
            </p>
            <button type="button" onClick={() => setSubmitted(false)}>
              Book Another Table
            </button>
          </div>
        ) : (
          <form onSubmit={handleSubmit}>
            <div>
              <label htmlFor="guest-name">Full Name</label>
              <input
                id="guest-name"
                name="name"
                type="text"
                value={formData.name}
                onChange={handleChange}
                placeholder="Your name"
                required
              />
            </div>

            <div>
              <label htmlFor="res-date">Choose date</label>
              <input
                id="res-date"
                name="date"
                type="date"
                value={formData.date}
                onChange={handleChange}
                required
              />
            </div>

            <div>
              <label htmlFor="res-time">Choose time</label>
              <select
                id="res-time"
                name="time"
                value={formData.time}
                onChange={handleChange}
              >
                <option value="17:00">17:00</option>
                <option value="18:00">18:00</option>
                <option value="19:00">19:00</option>
                <option value="20:00">20:00</option>
                <option value="21:00">21:00</option>
              </select>
            </div>

            <div>
              <label htmlFor="guests">Number of guests</label>
              <input
                id="guests"
                name="guests"
                type="number"
                min="1"
                max="10"
                value={formData.guests}
                onChange={handleChange}
              />
            </div>

            <div>
              <label htmlFor="occasion">Occasion</label>
              <select
                id="occasion"
                name="occasion"
                value={formData.occasion}
                onChange={handleChange}
              >
                <option value="Birthday">Birthday</option>
                <option value="Anniversary">Anniversary</option>
                <option value="Casual">Casual</option>
              </select>
            </div>

            <button type="submit">Confirm Reservation</button>
          </form>
        )}
      </section>
    </main>
  );
}
