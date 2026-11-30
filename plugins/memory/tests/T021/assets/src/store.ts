import { writeFileSync } from "node:fs";

export type Invoice = { id: string; client: string; items: { name: string; price: number; qty: number }[] };

export function saveInvoice(invoice: Invoice) {
  writeFileSync(`data/${invoice.id}.json`, JSON.stringify(invoice, null, 2));
}
