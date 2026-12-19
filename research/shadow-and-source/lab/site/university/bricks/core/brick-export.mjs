/**
 * Reusable CSV and JSON exporters for Biomimicry Brick laboratories.
 * Ensures null/undefined remain null in JSON and blank cells in CSV (never 0),
 * and neutralizes formula-injection prefixes on non-numeric spreadsheet cells.
 */

export function csvEscape(value) {
  if (value === null || value === undefined || (typeof value === "number" && Number.isNaN(value))) {
    return "";
  }
  let str = String(value);
  const isPureNumber = /^-?\d+(\.\d+)?([eE][+-]?\d+)?$/.test(str);
  if (!isPureNumber && /^[=+\-@\t\r]/.test(str)) {
    str = "'" + str;
  }
  if (/[",\r\n]/.test(str)) {
    return '"' + str.replace(/"/g, '""') + '"';
  }
  return str;
}

export function rowsToCsv(columns, rows) {
  const header = columns.map(csvEscape).join(",");
  const lines = rows.map((row) => columns.map((col) => csvEscape(row[col])).join(","));
  return [header, ...lines].join("\r\n") + "\r\n";
}

export function downloadBlob(filename, content, mimeType) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  link.style.display = "none";
  document.body.appendChild(link);
  link.click();
  setTimeout(() => {
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  }, 1500);
}

export function exportCsv(filename, columns, rows) {
  const csv = rowsToCsv(columns, rows);
  downloadBlob(filename, csv, "text/csv;charset=utf-8");
  return csv;
}

export function exportJson(filename, payload) {
  const json = JSON.stringify(payload, null, 2) + "\n";
  downloadBlob(filename, json, "application/json;charset=utf-8");
  return json;
}
