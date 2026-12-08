# Supply chain, procurement and store prompts (P26–P29)

For supply chain managers, procurement and purchase officers, store officers, inventory managers and warehouse supervisors. See the [library README](README.md) for how to use these.

---

## P26 — Stock shortage check

- **Role:** Store Officer / Inventory Manager
- **Purpose:** Find items that will run short before they stop production.

```text
Act as a garment factory inventory manager. I am uploading our stock sheet.
1. Recalculate closing stock = opening + received − issued and flag mismatches.
2. Calculate the net position = closing stock + on order − required for open orders.
3. List items that are (a) short even after pending orders, (b) covered only if a delayed delivery arrives on time, or (c) below reorder level with nothing on order.
4. For each item in the list, recommend an action (raise PO, expedite, find an alternative supplier, inform merchandising) and the urgency, considering the supplier lead time.
Output a table plus a 100-word summary.

[UPLOAD FILE]
```

- **Example input:** [inventory-stock.csv](../sample-data/inventory-stock.csv)
- **Expected output:** White jersey FAB-002 (−2,750 kg, nothing on order) and fleece FAB-005 (−1,900 kg, delivery delayed) are short. Sewing thread TRM-106 is below reorder with no PO. Zipper TRM-104 depends on the delayed 9 Dec delivery. Polo buttons and carton are below reorder but covered by pending POs.
- **Check before using:** Physical stock may differ from the system. Count critical items before raising emergency POs.

## P27 — Supplier delivery follow-up and risk assessment

- **Role:** Procurement Officer
- **Purpose:** Respond to a supplier delay and judge its impact.

```text
Here is a supplier email about a delayed delivery, and our requirement: [PO-6604 needs 9,000 zippers; sewing of the zipper operation must start by 5 Dec; ex-factory 22 Dec].
1. Summarize what the supplier is promising (quantities and dates).
2. Assess the impact on our production and shipment.
3. Draft a firm but polite reply that accepts or rejects the partial delivery [CHOOSE], asks for confirmation of exact dates, and requests the test report in advance.
4. List what we should tell the merchandiser and the buyer.

Supplier email:
[PASTE EMAIL]
```

- **Example input:** [supplier-email.md](../sample-data/text-samples/supplier-email.md)
- **Expected output:** A summary (8,000 pcs on 9 Dec, 1,000 on 15 Dec), the impact (zipper operation starts about 4 days late), a draft reply and internal notes.
- **Check before using:** Commercial commitments, such as accepting a partial delivery or any penalty, need approval from your manager.

## P28 — Raw material requirement calculation

- **Role:** Procurement / Merchandiser
- **Purpose:** Calculate material requirements for an order, with wastage.

```text
Calculate the material requirement for an order of [15,000] hoodies, size ratio S:M:L:XL = [1:3:4:2].
Consumption per dozen: fleece [9.6] kg, rib [0.8] kg, zipper [12] pcs, drawcord [12] pcs, main label [12] pcs.
Wastage allowance: fabric [6]%, trims [3]%.
1. Show the calculation for each item.
2. Compare with stock in hand: [PASTE STOCK] and show the quantity to purchase.
Present a purchase requisition table.
```

- **Expected output:** Requirement = qty ÷ 12 × consumption × (1 + wastage). For example, fleece = 1,250 dozen × 9.6 × 1.06 = 12,720 kg.
- **Check before using:** Consumption must come from the approved CAD marker. Different sizes may have different consumption.

## P29 — Purchase order draft and checklist

- **Role:** Purchase Officer
- **Purpose:** Draft a clear PO and catch missing fields.

```text
Draft a purchase order for [ITEM] from [SUPPLIER] with these details: [quantity, unit price, colour, specification, delivery date, delivery place, payment terms, required certificates/tests].
Then check the PO against this checklist and list anything missing: item code, full specification, colour/lab dip reference, quantity and unit, unit price and currency, delivery date and Incoterm, packing requirement, test/certificate requirement, penalty for late delivery, payment terms, authorized signatory.
```

- **Expected output:** A PO draft plus a list of missing fields.
- **Check before using:** Prices, terms and signatories. Use your company's official PO template and ERP for the final document.
