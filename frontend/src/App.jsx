import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [prompt, setPrompt] = useState("");
  const [editInstruction, setEditInstruction] = useState("");

  const [form, setForm] = useState({
    customer_name: "",
    product_name: "",
    strength: "",
    batch_number: "",
    manufacturing_date: "",
    expiry_date: "",
    complaint_description: "",
    severity: "",
    priority: "",
    next_action: "",
  });

  async function handleGenerate() {
    try {
      const res = await axios.post(
        "http://localhost:8000/api/complaints/log",
        {
          prompt: prompt
        }
      );

      setForm(res.data);
    } catch (err) {
      alert("Backend not reachable");
      console.log(err);
    }
  }
  const applyChanges = async () => {
    try {
      const response = await axios.post(
        "http://localhost:8000/api/complaints/edit",
        {
          complaint: form,
          instruction: editInstruction,
        }
      );

      setForm(response.data);
      setEditInstruction("");
    } catch (error) {
      console.error(error);
    }
  };

  const saveComplaint = async () => {
    try {
      await axios.post(
        "http://localhost:8000/api/complaints/save",
        form
      );

      alert("Complaint saved successfully!");
    } catch (error) {
      console.error(error);
      alert("Failed to save complaint.");
    }
  };

  function input(label, key) {
    return (
      <>
        <label>{label}</label>

        <input
          value={form[key]}
          onChange={(e) =>
            setForm({
              ...form,
              [key]: e.target.value,
            })
          }
        />
      </>
    );
  }

  return (
    <div className="container">
      <div className="left">

        <h2>Customer Complaint Form</h2>

        {input("Customer", "customer_name")}

        {input("Product", "product_name")}

        {input("Strength", "strength")}

        {input("Batch", "batch_number")}

        {input("Manufacturing Date", "manufacturing_date")}

        {input("Expiry Date", "expiry_date")}

        <label>Description</label>

        <textarea
          rows="4"
          value={form.complaint_description}
          onChange={(e) =>
            setForm({
              ...form,
              complaint_description: e.target.value
            })
          }
        />

        {input("Severity", "severity")}

        {input("Priority", "priority")}

        {input("Next Action", "next_action")}

      </div>

      <div className="right">

        <h2>AI Copilot</h2>

        <textarea
          rows="8"
          placeholder="Describe customer complaint..."
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />

        <button onClick={handleGenerate}>
          Generate Complaint
        </button>
        <hr />

        <h3>Edit Complaint</h3>

        <textarea
          value={editInstruction}
          onChange={(e) => setEditInstruction(e.target.value)}
          placeholder="Example:
Batch number should be CHG260712A.
Priority should be High."
        />

        <button onClick={applyChanges}>
          Apply Changes
        </button>

        <button onClick={saveComplaint}>
          Save Complaint
        </button>

      </div>

    </div>
  );
}

export default App;