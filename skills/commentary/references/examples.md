# Comment examples: before and after

Each example shows a comment an agent might write, a fixed version, and the rule behind the fix. The languages vary on purpose; the rules don't.

## Contents

1. [Narrating how the code works](#1-narrating-how-the-code-works)
2. [Comments that excuse unclear code](#2-comments-that-excuse-unclear-code)
3. [Section comments inside a function](#3-section-comments-inside-a-function)
4. [Doc comments that restate the signature](#4-doc-comments-that-restate-the-signature)
5. [References to the conversation](#5-references-to-the-conversation)
6. [Plans and phases that only existed in chat](#6-plans-and-phases-that-only-existed-in-chat)
7. [Local and ignored files](#7-local-and-ignored-files)
8. [Progress reports and change history](#8-progress-reports-and-change-history)
9. [Commented-out code and placeholders](#9-commented-out-code-and-placeholders)
10. [Unidiomatic code](#10-unidiomatic-code)
11. [Bug fixes](#11-bug-fixes)
12. [Magic numbers](#12-magic-numbers)
13. [Copied code and external references](#13-copied-code-and-external-references)
14. [TODOs](#14-todos)
15. [Stale comments](#15-stale-comments)
16. [Filler, hedging and attribution](#16-filler-hedging-and-attribution)
17. [Dense code](#17-dense-code)
18. [Warnings that belong inside a body](#18-warnings-that-belong-inside-a-body)
19. [Commit messages](#19-commit-messages)
20. [Special characters](#20-special-characters)
21. [AI-style slop](#21-ai-style-slop)
22. [Unchecked numbers](#22-unchecked-numbers)

The "Before" samples in sections 8, 16 and 20 contain emoji and typographic characters on purpose, to show what to avoid. Everything else in this file is plain ASCII.

---

## 1. Narrating how the code works

Before:

```python
def active_emails(users):
    # Create an empty list to store the results
    result = []
    # Loop through each user
    for u in users:
        # Check if the user is active
        if u.active:
            # Add the email to the list
            result.append(u.email)
    # Return the list
    return result
```

After:

```python
def active_emails(users):
    return [u.email for u in users if u.active]
```

Every comment restated the line below it. The name and one line say everything.

## 2. Comments that excuse unclear code

Before:

```python
# ll = last login, 30 = days before a user counts as inactive
if (now - u.ll).days > 30:
    deactivate(u)
```

After:

```python
INACTIVE_AFTER = timedelta(days=30)

if now - user.last_login > INACTIVE_AFTER:
    deactivate(user)
```

The comment was a glossary for bad names. Fix the names and the comment has nothing left to say.

## 3. Section comments inside a function

Before:

```go
func ImportOrders(path string) error {
	// Step 1: read the file
	// ... 15 lines ...
	// Step 2: parse the CSV
	// ... 20 lines ...
	// Step 3: validate rows
	// ... 25 lines ...
	// Step 4: save to the database
	// ... 10 lines ...
}
```

After:

```go
// ImportOrders loads orders from a CSV export and saves the valid ones.
// Invalid rows are logged and skipped, so one bad row doesn't block the
// rest of the import.
func ImportOrders(path string) error {
	rows, err := readCSV(path)
	if err != nil {
		return err
	}
	return saveOrders(validOrders(rows))
}
```

Section labels became function names. The one comment left sits at the head and states the behavior a caller needs to know.

## 4. Doc comments that restate the signature

Before:

```python
def send_invoice(invoice: Invoice, retry: bool = True) -> bool:
    """Send invoice.

    Args:
        invoice (Invoice): The invoice.
        retry (bool): Whether to retry.

    Returns:
        bool: True or False.
    """
```

After:

```python
def send_invoice(invoice: Invoice, retry: bool = True) -> bool:
    """Email the invoice PDF to the customer's billing contact.

    Returns False if the customer has no billing contact. Raises MailError
    if delivery still fails after retries.
    """
```

The types and parameter names were already in the signature. The useful part is the contract: who receives it, and the two ways it can fail.

## 5. References to the conversation

Before:

```python
# The user wants dates in DD/MM/YYYY, as discussed above
DATE_FORMAT = "%d/%m/%Y"
```

After:

```python
# Matches the date format printed on paper invoices.
DATE_FORMAT = "%d/%m/%Y"
```

"The user" and "above" point into a chat nobody else can read. State the reason itself. If the only reason is "someone asked for it", write no comment: the format string speaks for itself.

Before:

```ts
// Per your request, I've made this async so it doesn't block
export async function loadSettings(): Promise<Settings> {
```

After:

```ts
export async function loadSettings(): Promise<Settings> {
```

The comment was a chat message. `async` in the signature already says it.

## 6. Plans and phases that only existed in chat

Before:

```ts
// Phase 2: this gets replaced by the event bus from the new design
function notifyUser(user: User, message: string) {
```

After, when the plan is tracked as an issue:

```ts
// Sends email synchronously, so a slow mail server delays the request.
// TODO(#231): publish to the event bus instead.
function notifyUser(user: User, message: string) {
```

After, when the plan isn't written down anywhere:

```ts
// Sends email synchronously, so a slow mail server delays the request.
function notifyUser(user: User, message: string) {
```

"Phase 2" and "the new design" existed only in a conversation. Say what the code does today and what that costs. If the plan matters, open an issue or commit a design doc first, then link it.

Before:

```rust
// Step 3 of the migration plan: keep the old field until clients update
#[serde(alias = "userName")]
pub user_name: String,
```

After:

```rust
// Accepts the camelCase key that mobile clients before v4.2 still send.
#[serde(alias = "userName")]
pub user_name: String,
```

The reader needs to know why the alias exists and when it can go, not where it sat in someone's plan.

Before:

```python
# In memory for now; a Redis backend can be swapped in later.
_buckets: dict[str, TokenBucket] = {}
```

After:

```python
# Buckets live in process memory, so each server instance enforces its own limit.
# TODO: move them to a shared store before running more than one instance.
_buckets: dict[str, TokenBucket] = {}
```

"For now" and "later" hint at a plan without saying what it is. A TODO says what's missing and what happens until it's done, and anyone can find it with a search.

The same goes for commit messages. Before:

```text
Nothing reads the snapshot yet; wiring it into checkout is the next step.
```

After:

```text
Nothing reads the snapshot; checkout still calls get_rate directly.
```

## 7. Local and ignored files

Before:

```python
# Threshold from my benchmark run, results in out/bench.csv
# (see C:\Users\dev\notes\perf.md for details)
SMALL_TABLE_LIMIT = 64
```

After:

```python
# Above 64 entries the dict lookup beats the linear scan
# (benchmarks/lookup_bench.py).
SMALL_TABLE_LIMIT = 64
```

`out/` is gitignored and the notes exist on one machine. Move the conclusion into the comment and point at a script that is committed.

Before:

```js
// Uses the key from my .env.local
const stripe = new Stripe(process.env.STRIPE_API_KEY);
```

After:

```js
const stripe = new Stripe(process.env.STRIPE_API_KEY);
```

The variable name already says where the key comes from. If setup needs explaining, `.env.example` or the README is the place, because they are committed.

## 8. Progress reports and change history

Before:

```js
// UPDATED: now uses the new caching layer (fixed the bug from before)
// Added retry logic as requested
async function getProfile(id) {
```

After:

```js
// Profiles are cached for 5 minutes. Cache misses retry the profile
// service up to 3 times, since it drops requests during deploys.
async function getProfile(id) {
```

"Updated", "now", "new", "fixed", "added" and "as requested" describe the edit, not the code. The commit message gets the history; the comment gets the behavior and the reason.

Before:

```python
def parse_line(line):
    # Changed from split(",") to the csv module to handle quoted commas
    return next(csv.reader([line]))
```

After:

```python
def parse_line(line):
    return next(csv.reader([line]))  # fields can contain quoted commas
```

Keep the reason (why not `split`), drop the story ("changed from").

Before:

```go
// DONE: validation works now ✅
func validate(o Order) error {
```

After:

```go
func validate(o Order) error {
```

A status report to whoever was watching the work. Delete it.

## 9. Commented-out code and placeholders

Before:

```python
# old approach, keeping just in case
# for row in rows:
#     db.insert(row)
db.bulk_insert(rows)
```

After:

```python
db.bulk_insert(rows)
```

Version control keeps the old approach. Dead code in comments goes stale and confuses searches.

Before, written into a real file:

```ts
export function parseConfig(raw: string): Config {
  // ... existing validation logic ...
  return config;
}
```

After: the full function, with its validation code intact. An elision comment in a file deletes whatever it stands for.

## 10. Unidiomatic code

Before:

```js
if (value == null) return fallback;
```

After:

```js
// == null on purpose: matches both null and undefined.
if (value == null) return fallback;
```

Most style guides ban `==`, so a reviewer would "fix" this to `=== null` and break `undefined`. The comment stops that.

Before:

```java
int mid = low + (high - low) / 2;
```

After:

```java
// Not (low + high) / 2: the sum overflows int on very large arrays.
// https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/
int mid = low + (high - low) / 2;
```

The odd-looking form is deliberate. The comment says what the obvious version gets wrong and links the explanation.

## 11. Bug fixes

Before:

```ts
// fix
const day = new Date(Date.UTC(year, month - 1, date));
```

After:

```ts
// Build the date in UTC. new Date(year, month - 1, date) gives local
// midnight, which toISOString() turns into the previous day on servers
// east of UTC (#1042).
const day = new Date(Date.UTC(year, month - 1, date));
```

"fix" tells nobody what would break. The new comment explains what goes wrong without the odd-looking code and links the issue.

Before:

```python
# Fixed bug where empty carts crashed checkout
if not cart.items:
    return Receipt.empty()
```

After:

```python
if not cart.items:
    return Receipt.empty()
```

Not every bug fix needs a comment. This guard reads naturally on its own; the bug story goes in the commit message.

## 12. Magic numbers

Before:

```python
if len(local_part) > 64:  # too long
    raise InvalidAddress(address)
```

After:

```python
# RFC 5321 section 4.5.3.1.1: the local part of an address is at most 64 octets.
MAX_LOCAL_PART_OCTETS = 64

if len(local_part.encode()) > MAX_LOCAL_PART_OCTETS:
    raise InvalidAddress(address)
```

"Too long" says nothing `>` didn't. The source of the number is what a reader can't guess. Writing it down also exposed the bug: the limit is in octets, not characters.

## 13. Copied code and external references

Link only URLs you already have: fetched or used earlier in the conversation, already in the repository, or in material the user gave you. Don't search or fetch pages just to add a link.

Before:

```ts
// found this online
export function slugify(text: string): string {
```

After:

```ts
// Adapted from example-lib v2.1.0 (MIT):
// https://github.com/example-org/example-lib/blob/v2.1.0/src/slugify.ts
export function slugify(text: string): string {
```

A permalink to the original lets readers check for upstream fixes and confirms the license.

Before:

```python
# random delay so clients don't all retry at once
delay = random.uniform(0, min(cap, base * 2 ** attempt))
```

After:

```python
# Exponential backoff with full jitter:
# https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/
delay = random.uniform(0, min(cap, base * 2 ** attempt))
```

Naming the technique and linking it explains the formula better than paraphrasing it.

After, when you don't already have the URL:

```python
# Exponential backoff with full jitter (AWS Architecture Blog,
# "Exponential Backoff And Jitter").
delay = random.uniform(0, min(cap, base * 2 ** attempt))
```

Naming the source is enough for a reader to find it. Looking it up just to paste a link costs a search and risks a wrong URL.

## 14. TODOs

Before:

```go
// TODO: fix this later
// TODO: finish the rest in phase 3
```

After:

```go
// TODO(#318): support mixed-currency carts. Until then they are rejected
// with ErrMixedCurrency.
```

Without an issue tracker, the TODO still has to stand on its own:

```python
# TODO: paginate. This fetches every row, so accounts with more than
# 10,000 orders time out.
```

## 15. Stale comments

Before:

```python
# Retry 3 times
for attempt in range(5):
```

After:

```python
MAX_ATTEMPTS = 5

for attempt in range(MAX_ATTEMPTS):
```

Someone changed the number and not the comment. A named constant can't drift out of sync with itself.

## 16. Filler, hedging and attribution

Before:

```python
# This function is responsible for calculating the order total. Here we
# simply loop over the items and sum them up. This robust implementation
# handles all edge cases elegantly! 🎉
def order_total(items):
```

After:

```python
# Returned items have negative quantities, so refunds reduce the total.
def order_total(items):
```

Drop the narration and the self-praise. Keep the one fact a reader couldn't guess.

Before:

```js
// I think this should handle most cases, hopefully
function isValidHost(host) {
```

After:

```js
// Rejects IPv6 literals such as [::1]; only names and IPv4 are accepted.
function isValidHost(host) {
```

Replace the hedge with the specific limitation.

Before:

```rust
// Generated by Claude: optimized version
fn checksum(data: &[u8]) -> u32 {
```

After:

```rust
fn checksum(data: &[u8]) -> u32 {
```

Tool attribution tells the reader nothing about the code. Add it only if the project requires it.

## 17. Dense code

Decoding a BC1 (DXT1) texture block. Before, with comments that narrate the operators:

```c
// shift color right by 11 and mask with 0x1F
uint8_t r5 = (color >> 11) & 0x1F;
// shift r5 left by 3 and OR with r5 shifted right by 2
uint8_t r8 = (uint8_t)((r5 << 3) | (r5 >> 2));
// shift indices right by 2*i and mask with 3
uint32_t sel = (indices >> (2 * i)) & 0x3;
```

After:

```c
// Endpoint colors are RGB565; red is the top 5 bits.
uint8_t r5 = (color >> 11) & 0x1F;
// Widen 5 bits to 8 by copying the top bits into the low bits,
// so 0x1F maps to 0xFF rather than 0xF8.
uint8_t r8 = (uint8_t)((r5 << 3) | (r5 >> 2));

// 16 texels with a 2-bit palette index each; texel i is bits 2i..2i+1.
uint32_t sel = (indices >> (2 * i)) & 0x3;
```

The narrated version repeats the operators, which the reader can already see; the same code with no comments is just as opaque. The fixed comments say what each line means in the format's terms (RGB565, palette index, texel i), which is exactly what a reader can't get at a glance. These are "what" comments inside a body, and they're welcome here because the code can't be made obvious without making it slower.

```c
// Spread the low 16 bits of x so bit n lands at bit 2n (Morton/Z-order encode).
x = (x | (x << 8)) & 0x00FF00FF;
x = (x | (x << 4)) & 0x0F0F0F0F;
x = (x | (x << 2)) & 0x33333333;
x = (x | (x << 1)) & 0x55555555;
```

One comment for the block, naming the technique so the reader can look it up.

## 18. Warnings that belong inside a body

These are the comments that should stay inside a function: short, and about something a reader would otherwise get wrong.

```python
def shutdown(self):
    self.server.stop()
    # Flush after stop(): requests still in flight write to the buffer.
    self.buffer.flush()
```

```c
/* Must hold dev->lock: the IRQ handler reads tx_head concurrently. */
dev->tx_head = next;
```

## 19. Commit messages

The same rules apply outside the code.

Before:

```text
Phase 2 done: implemented caching as discussed, fixed the stuff from earlier
```

After:

```text
Cache profile lookups for 5 minutes

Profile pages called the profile service on every request, which
dominated p95 latency. Cache misses retry up to 3 times because the
service drops requests during deploys.
```

## 20. Special characters

Before:

```ts
// Converts px → rem — assumes a 16px root font size… see “Theming” in docs/styles.md.
```

After:

```ts
// Converts px to rem, assuming a 16px root font size. See "Theming" in docs/styles.md.
```

Before:

```c
/* Valid levels: 0 ≤ level ≤ 9, each × 1024 bytes of window. */
```

After:

```c
/* Valid levels: 0 <= level <= 9, each adding 1024 bytes of window. */
```

The arrow, em dash, ellipsis, curly quotes, less-than-or-equal and multiplication signs all need a key code or a copy-paste to type, so nobody types them in a comment. Each one can also turn into junk characters when the file passes through a tool that assumes a different encoding. Plain ASCII says the same thing.

## 21. AI-style slop

Before:

```python
# This crucial helper seamlessly leverages a robust caching layer, ensuring
# not just speed, but also reliability, scalability, and maintainability.
def get_rates():
```

After:

```python
# Cached for 10 minutes: the rates API allows 100 calls per hour.
def get_rates():
```

Every word of the first version could describe any function. The second says the two facts a reader needs.

Before:

```js
// **Important:** It's worth noting that we need to ensure the token is
// refreshed before it expires!
```

After:

```js
// Refresh 60 s early: a token can expire while the request is in flight.
```

Drop the bold, the stock phrase and the exclamation mark. State the rule and the reason.

## 22. Unchecked numbers

Before:

```python
# Decimal, not float: 2000 * (1 - 0.8) is 399.99999999999994 as a float.
discounted = Decimal(price_cents) * (100 - Decimal(str(percent))) / 100
```

After, with the value actually run (Python prints `399.9999999999999`):

```python
# Decimal, not float: 2000 * (1 - 0.8) is 399.9999999999999 as a float.
discounted = Decimal(price_cents) * (100 - Decimal(str(percent))) / 100
```

After, without running it:

```python
# Decimal, not float: float error can leave a result just below a whole cent.
discounted = Decimal(price_cents) * (100 - Decimal(str(percent))) / 100
```

The first version looks precise and is wrong: 399.99999999999994 is a different float. A reader who checks it stops trusting the rest of the comments. Quote a number only after running it; otherwise describe the effect.
