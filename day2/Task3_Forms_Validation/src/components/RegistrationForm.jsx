import { useState } from "react";
import { useForm } from "../hooks/useForm";
import { validateForm } from "../hooks/validation";

const initialValues = {
  name: "",
  email: "",
  password: "",
  confirmPassword: "",
  country: "",
  gender: "",
  acceptTerms: false,
};

function RegistrationForm() {
  const {
    values,
    errors,
    touched,
    handleChange,
    handleBlur,
    handleSubmit,
    resetForm,
  } = useForm(initialValues, validateForm);

  const [submitting, setSubmitting] = useState(false);
  const [success, setSuccess] = useState("");

  async function onSubmit(event) {
    const isValid = handleSubmit(event);

    if (!isValid) return;

    setSubmitting(true);
    setSuccess("");

    await new Promise((resolve) => setTimeout(resolve, 1200));

    setSubmitting(false);
    setSuccess(`Registration successful! Welcome, ${values.name}.`);
    resetForm();
  }

  function fieldError(name) {
    return touched[name] && errors[name] ? (
      <span className="error">{errors[name]}</span>
    ) : null;
  }

  return (
    <section className="page">
      <h1>Registration Form</h1>
      <p>Complete all fields to create your account.</p>

      {success && <div className="success-message">{success}</div>}

      <form className="form-card" onSubmit={onSubmit} noValidate>
        <label htmlFor="name">Full Name</label>
        <input
          id="name"
          name="name"
          type="text"
          value={values.name}
          onChange={handleChange}
          onBlur={handleBlur}
          aria-invalid={Boolean(touched.name && errors.name)}
          placeholder="Enter your full name"
        />
        {fieldError("name")}

        <label htmlFor="email">Email Address</label>
        <input
          id="email"
          name="email"
          type="email"
          value={values.email}
          onChange={handleChange}
          onBlur={handleBlur}
          aria-invalid={Boolean(touched.email && errors.email)}
          placeholder="demo@example.com"
        />
        {fieldError("email")}

        <label htmlFor="password">Password</label>
        <input
          id="password"
          name="password"
          type="password"
          value={values.password}
          onChange={handleChange}
          onBlur={handleBlur}
          aria-invalid={Boolean(touched.password && errors.password)}
          placeholder="Minimum 8 characters"
        />
        {fieldError("password")}

        <label htmlFor="confirmPassword">Confirm Password</label>
        <input
          id="confirmPassword"
          name="confirmPassword"
          type="password"
          value={values.confirmPassword}
          onChange={handleChange}
          onBlur={handleBlur}
          aria-invalid={Boolean(touched.confirmPassword && errors.confirmPassword)}
          placeholder="Re-enter password"
        />
        {fieldError("confirmPassword")}

        <label htmlFor="country">Country</label>
        <select
          id="country"
          name="country"
          value={values.country}
          onChange={handleChange}
          onBlur={handleBlur}
          aria-invalid={Boolean(touched.country && errors.country)}
        >
          <option value="">Select a country</option>
          <option value="India">India</option>
          <option value="USA">USA</option>
          <option value="UK">United Kingdom</option>
          <option value="Canada">Canada</option>
        </select>
        {fieldError("country")}

        <fieldset>
          <legend>Gender</legend>
          <label className="choice">
            <input
              type="radio"
              name="gender"
              value="Male"
              checked={values.gender === "Male"}
              onChange={handleChange}
              onBlur={handleBlur}
            />
            Male
          </label>

          <label className="choice">
            <input
              type="radio"
              name="gender"
              value="Female"
              checked={values.gender === "Female"}
              onChange={handleChange}
              onBlur={handleBlur}
            />
            Female
          </label>

          <label className="choice">
            <input
              type="radio"
              name="gender"
              value="Other"
              checked={values.gender === "Other"}
              onChange={handleChange}
              onBlur={handleBlur}
            />
            Other
          </label>
          {fieldError("gender")}
        </fieldset>

        <label className="choice">
          <input
            type="checkbox"
            name="acceptTerms"
            checked={values.acceptTerms}
            onChange={handleChange}
            onBlur={handleBlur}
          />
          I accept the terms and conditions
        </label>
        {fieldError("acceptTerms")}

        <button type="submit" disabled={submitting}>
          {submitting ? "Submitting..." : "Register"}
        </button>
      </form>
    </section>
  );
}

export default RegistrationForm;
