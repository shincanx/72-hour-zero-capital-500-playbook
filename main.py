import os

TEXT = """72 HOURS, $0 TO $500: SHOPIFY SPEED FIXES
Hour 0-2: Upwork.com, search "Shopify slow store", filter: posted in last 24h, budget $100+, under 5 proposals. Buyer: Shopify store owners losing sales to 5s+ load times. Offer: speed audit + fix (compress images, remove 3 unused apps, lazy-load) in 24h, $150, paid on delivery via Upwork escrow. Proposal: "Hi, I fix slow Shopify stores in 24h for $150 flat. Your store loads in 6s; I will get it under 3s or you pay nothing. Reply YES and I start today."
Hour 3-24: On Upwork, build the fix with your AI coding assistant from the Lighthouse report; send before/after screenshots in the Upwork chat. Client releases $150. Total $150.
Hour 25-48: Same offer to a second Upwork client, $150, same proposal. Total $300.
Hour 49-72: Message client 1 on Upwork to upsell checkout-page speed + mobile fixes, $200, message: "Want the same for checkout? $200, done tomorrow, pay on delivery." Total $500."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
