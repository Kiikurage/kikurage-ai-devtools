import PDFDocument from "pdfkit";
import { createWriteStream } from "node:fs";
import type { Invoice } from "./store";

export function writePdf(invoice: Invoice, path: string) {
  const doc = new PDFDocument();
  doc.pipe(createWriteStream(path));
  doc.fontSize(20).text(`請求書 ${invoice.id}`);
  doc.fontSize(12).text(`${invoice.client} 御中`);
  for (const item of invoice.items) {
    doc.text(`${item.name} x ${item.qty}`);
  }
  doc.end();
}
