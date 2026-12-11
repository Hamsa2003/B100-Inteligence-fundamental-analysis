import React, { useEffect, useState } from "react";
import API from "./api";
import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement
} from "chart.js";

ChartJS.register(LineElement, CategoryScale, LinearScale, PointElement);

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    API.get("/profit/").then(res => setData(res.data));
  }, []);

  const chartData = {
    labels: data.map(d => d.year),
    datasets: [
      {
        label: "Net Profit",
        data: data.map(d => d.net_profit),
      }
    ]
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Nifty Financial Dashboard</h2>
      <Line data={chartData} />
    </div>
  );
}

export default App;