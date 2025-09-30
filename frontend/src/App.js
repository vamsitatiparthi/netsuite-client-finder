import React, { useEffect, useState } from "react";
import axios from "axios";
import { CSVLink } from "react-csv";

function App() {
  const [companies, setCompanies] = useState([]);

  useEffect(() => {
    fetchCompanies();
  }, []);

  const fetchCompanies = async () => {
    const res = await axios.get("http://127.0.0.1:8000/companies");
    setCompanies(res.data);
  };

  const handlePrint = () => {
    window.print();
  };

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">NetSuite Client Finder</h1>

      <div className="mb-4">
        <button
          className="bg-blue-500 text-white px-4 py-2 rounded mr-2"
          onClick={handlePrint}
        >
          Print
        </button>
        <CSVLink
          data={companies.flatMap(c => 
            c.technologies.map(t => ({
              Company: c.name,
              Website: c.website,
              Industry: c.industry,
              Country: c.country,
              ERP: t.technology_name
            }))
          )}
          filename={"netsuite_clients.csv"}
          className="bg-green-500 text-white px-4 py-2 rounded"
        >
          Download CSV
        </CSVLink>
      </div>

      <table className="table-auto border-collapse border border-gray-400 w-full">
        <thead>
          <tr className="bg-gray-200">
            <th className="border border-gray-400 px-2 py-1">Company</th>
            <th className="border border-gray-400 px-2 py-1">Website</th>
            <th className="border border-gray-400 px-2 py-1">Industry</th>
            <th className="border border-gray-400 px-2 py-1">Country</th>
            <th className="border border-gray-400 px-2 py-1">ERP Technologies</th>
          </tr>
        </thead>
        <tbody>
          {companies.map(c => (
            <tr key={c.id}>
              <td className="border border-gray-400 px-2 py-1">{c.name}</td>
              <td className="border border-gray-400 px-2 py-1">{c.website}</td>
              <td className="border border-gray-400 px-2 py-1">{c.industry}</td>
              <td className="border border-gray-400 px-2 py-1">{c.country}</td>
              <td className="border border-gray-400 px-2 py-1">
                {c.technologies.map(t => t.technology_name).join(", ")}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;
