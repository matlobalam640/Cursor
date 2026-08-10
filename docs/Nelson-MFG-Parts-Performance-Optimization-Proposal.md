# Nelson Manufacturing — Parts Website Performance Optimization Proposal

**Site:** https://www.nelsonmfg.com/parts/  
**Prepared for:** Nelson Manufacturing  
**Prepared by:** OnSource / Technical Support  
**Date:** August 10, 2026  
**Document type:** Findings summary + proposed work for client approval  
**Scope:** WordPress + WooCommerce instance at `/parts` (separate from the main website)

---

## 1. Executive Summary

The Parts store (`/parts`) is running on an aging server software stack with several configuration and maintenance issues that explain slow admin/login behavior and inconsistent storefront speed. A public and admin-level review shows the storefront can feel acceptable when page cache is warm, but **dynamic pages (cart, account, login, admin) are slow**, and the environment has **critical risks** (outdated PHP, failed/disabled cron, pending updates, large database, no object cache).

This document lists what we found, what we recommend optimizing, how we would approach the work in phases, and what we need approved before making changes.

**Primary goals after approval:**
1. Improve speed and reliability for customers (shop, cart, checkout, account).
2. Improve WordPress/WooCommerce admin responsiveness for staff.
3. Reduce security and compatibility risk (PHP and updates).
4. Stabilize caching, cron, and background jobs so performance gains stick.

---

## 2. Current Environment Snapshot

| Item | Current state | Notes |
|---|---|---|
| Platform | WordPress 6.9.1 + WooCommerce 11.0.0 | Core update available (7.0.3) |
| Theme | Hello Elementor 3.3.0 | Lightweight theme (good baseline) |
| Page builders | Elementor + Elementor Pro (+ WPBakery installed) | Possible builder overlap |
| Server | LiteSpeed behind Cloudflare | `x-turbo-charged-by: LiteSpeed` |
| PHP | **7.4.33** | End-of-life; security + performance risk |
| Database | MariaDB 10.6.x, **~758 MB** total | Large for this install; needs cleanup review |
| WP memory limit | 1 GB | Adequate |
| Page cache | WP Super Cache enabled (simple mode) | Lifetime 30 minutes |
| Object cache | **Not configured** | Recommended for WooCommerce |
| Cron / background jobs | Issues detected (cron disabled / failed events / loopback) | Affects cache cleanup, Woo tasks, updates |
| Active plugins | ~34 active (36 installed) | Includes several heavy integrations |
| Order backlog signal | **7,383** orders “Awaiting processing” shown in admin | Needs business + technical review |

---

## 3. Observed Performance (Baseline)

Measurements taken during review (external request timing). These are directional, not a full synthetic benchmark suite.

| URL / Area | Observed TTFB / load | Assessment |
|---|---|---|
| `/parts/` homepage | ~0.1–0.4s when warm; slower on cold/dynamic hits | OK when cached; inconsistent |
| Cart page | ~**5.0s** TTFB | Too slow |
| My Account | ~**4.2s** TTFB | Too slow |
| WP Login | ~**4.3s** TTFB | Too slow |
| WP Admin | Previously observed multi-second to ~9s class delays | Staff productivity impact |
| Main site `/` (comparison) | Generally faster than `/parts` dynamic pages | Separate WordPress instance |

**Frontend payload notes (homepage sample):**
- HTML ~216 KB
- Roughly **32** script tags and **70** stylesheet references detected
- Cloudflare currently reports `cf-cache-status: DYNAMIC` with very short `cache-control` (`max-age=3`), so edge caching is not helping HTML much

---

## 4. Key Findings (Why It Feels Slow)

### Critical
1. **PHP 7.4.33 is outdated**  
   No security updates; weaker performance vs modern PHP 8.1/8.2/8.3; WooCommerce roadmap pressure to move off 7.4.
2. **WordPress cron / loopback / background updates unhealthy**  
   Cache garbage collection, WooCommerce Action Scheduler, and maintenance jobs can stall or pile up.
3. **No persistent object cache (Redis/Memcached)**  
   WooCommerce especially benefits from object caching for repeated queries/options.
4. **Autoloaded options performance issue flagged by Site Health**  
   Common cause of slow every-page overhead.
5. **Large database (~758 MB)** and pending WooCommerce DB/maintenance items  
   Increases query cost and backup/restore risk.

### High impact
6. **Heavy plugin stack** on every request (WooCommerce, Elementor/Pro, Jetpack, tax, search, marketing pixels, import/export tools, etc.).
7. **Query Monitor active in production** (developer tooling) — should not remain enabled for normal live traffic.
8. **Pending updates** (WordPress core, multiple plugins including major jumps such as Elementor Pro / AvaTax, multiple themes).
9. **Possible page-builder overlap** (Elementor + WPBakery) adding unused complexity/weight if both are not required.
10. **Very large “Awaiting processing” order count (7,383)** — can stress admin screens and background processors if not intentional/archived.

### Medium
11. Two WordPress installs on one hosting account (`/` and `/parts`) can compete for CPU/RAM under load.
12. Cloudflare + LiteSpeed + WP Super Cache overlap needs tuning so caches cooperate instead of fighting.
13. Image/media and asset loading strategy not yet fully optimized (many CSS/JS requests).

---

## 5. Proposed Optimization Items (For Approval)

Below is the recommended work list. Items are grouped so you can approve by phase.

### Phase A — Stabilize & Protect (recommended first)
**Goal:** Safe baseline before aggressive changes.

| # | Item | Why | Client impact |
|---|---|---|---|
| A1 | Full backup (files + database) + restore verification plan | Required before PHP/plugin/core changes | Safety net |
| A2 | Staging copy (preferred) or maintenance window on production | Test risky updates safely | Lower downtime/risk |
| A3 | Document current plugin/theme inventory and business-critical features | Prevent breaking checkout/tax/shipping | Clarity |
| A4 | Confirm order backlog meaning (real work vs historical noise) | Avoid deleting/altering needed order data | Business decision |

**Approval needed:** Backup method, staging availability, maintenance window.

---

### Phase B — Platform Upgrades (highest technical priority)
**Goal:** Modern runtime + healthy WordPress/Woo foundation.

| # | Item | Why | Notes / risk |
|---|---|---|---|
| B1 | Upgrade PHP **7.4 → 8.1+** (prefer 8.2/8.3 if host/plugins support) | Security + speed + future Woo compatibility | Must test checkout, tax, Elementor, search |
| B2 | Update WordPress core (to supported current release) | Security/maintenance | After backup/staging validation |
| B3 | Run pending WooCommerce database updates / Action Scheduler health check | Prevent admin/background lag | Monitor failed actions |
| B4 | Repair cron/loopback/background update path | Restores scheduled cache cleanup and Woo jobs | May require host/cPanel cron setup |
| B5 | Apply safe plugin/theme updates in controlled batches | Close security gaps; reduce known bugs | Major version jumps need extra testing |

**Approval needed:** PHP target version and update window.

---

### Phase C — Performance Architecture
**Goal:** Make fast paths consistently fast.

| # | Item | Why | Notes |
|---|---|---|---|
| C1 | Implement **Redis (or Memcached) object cache** | Cuts repeated DB load for Woo/admin | Host must support Redis |
| C2 | Tune page cache strategy (WP Super Cache and/or LiteSpeed Cache; align with Cloudflare) | Improve anonymous browsing speed | Exclude cart/checkout/account correctly |
| C3 | Review/fix Cloudflare caching rules for cacheable HTML/static assets | Reduce origin load | Keep dynamic commerce pages uncached |
| C4 | Clean/reduce **autoload options** bloat | Faster every request | Requires careful DB review |
| C5 | Database optimization & cleanup (revisions, transients, expired sessions, orphaned data, optimize tables) | Shrink ~758 MB DB where safe | No order/customer data destruction without approval |
| C6 | Disable/remove production-only debug tools (e.g. Query Monitor) | Removes admin/runtime overhead | Keep available for troubleshooting windows |
| C7 | Remove unused plugins/themes; resolve Elementor vs WPBakery overlap | Less code loaded = faster + safer | Confirm which builder is required |

**Approval needed:** Permission to install Redis object cache drop-in; permission to deactivate/remove unused plugins/themes.

---

### Phase D — WooCommerce & Storefront Optimization
**Goal:** Faster shopping experience and healthier admin.

| # | Item | Why | Notes |
|---|---|---|---|
| D1 | Profile slow templates/queries (shop, product, cart, checkout, account) | Target real bottlenecks | Use staging + temporary profiling |
| D2 | Review FiboSearch / filters / large catalogs for query cost | Search can dominate TTFB | May need indexing settings tune-up |
| D3 | Review Jetpack modules — keep only required features | Jetpack can add front-end/admin weight | Confirm which modules Nelson uses |
| D4 | Optimize Elementor assets (unused CSS/JS, experiments, template bloat) | Reduce CSS/JS request count | Visual QA required |
| D5 | Image optimization (compression, correct sizes, lazy-load verification, WebP where appropriate) | Faster page render | Prefer non-destructive process |
| D6 | Cart/checkout script audit (tax, shipping, analytics, autocomplete) | Dynamic pages are currently slow | Must not break AvaTax / shipping / payments |
| D7 | Order/status housekeeping strategy for large awaiting-processing queue | Reduce admin strain | Business rules required from Nelson |

**Approval needed:** Confirmation of required Jetpack features, builders, and order-status handling rules.

---

### Phase E — Hosting Capacity & Dual-Site Review
**Goal:** Ensure VPS resources match real traffic + two WordPress sites.

| # | Item | Why | Notes |
|---|---|---|---|
| E1 | Review VPS CPU/RAM/IO against both WP sites | Two installs can contend for resources | May recommend plan resize |
| E2 | PHP workers / LiteSpeed concurrency tuning | Prevent queueing under load | Host-level change |
| E3 | Evaluate separating `/parts` onto optimized stack later (optional) | Cleaner scaling path | Only if Phase B–D still insufficient |
| E4 | Monitoring after changes (TTFB, error logs, failed jobs, checkout success) | Prove improvement + catch regressions | Share before/after report |

**Approval needed:** Permission for host-level tuning; budget approval if upgrade is recommended.

---

## 6. Recommended Approach (How We Will Work)

1. **Freeze risky live changes** until backup + approval are complete.  
2. **Baseline report** (this document) + optional short video/screens of current admin/store speed.  
3. **Staging first** whenever possible.  
4. Apply changes in **small batches**, test after each batch:
   - Homepage / category / product
   - Add to cart
   - Checkout (including tax + shipping)
   - Account login
   - WP Admin key screens
5. Keep a **rollback path** (backup restore / plugin re-enable).  
6. Deliver a **before/after performance report** with completed items and remaining recommendations.

### Suggested sequence
**A → B → C → D → E**  
Skipping straight to plugin tweaks without PHP/cron/object-cache work usually produces short-lived gains.

---

## 7. What We Will Not Do Without Explicit Approval

- Delete orders, customers, or historical commercial data  
- Change payment, tax (AvaTax), or shipping live settings except for tested updates  
- Remove Elementor/WPBakery or other business-critical plugins without confirmation  
- Redesign the site visually (optimization only, unless requested)  
- Migrate hosts or merge the two WordPress sites (separate project)

---

## 8. Expected Outcomes (Realistic)

After Phases A–C (and key D items), typical results on similar WooCommerce stacks:
- Faster and more consistent storefront browsing for anonymous users  
- Noticeably better admin / login / account responsiveness  
- Fewer stalled background jobs and cache inconsistencies  
- Lower security risk from outdated PHP and plugins  

Exact gains depend on catalog size, traffic, and how many unused plugins/features can be removed. We will measure and report actual before/after numbers.

---

## 9. Client Decisions Needed (Approval Checklist)

Please approve or mark preferences:

- [ ] **Approve Phase A** (backup + staging/maintenance plan)
- [ ] **Approve Phase B** (PHP upgrade + core/plugin updates on staging then production)
- [ ] Preferred PHP target: ☐ 8.1  ☐ 8.2  ☐ 8.3 (recommended if compatible)
- [ ] **Approve Phase C** (object cache + cache tuning + DB/autoload cleanup)
- [ ] Permission to **deactivate/remove** unused plugins/themes after confirmation list
- [ ] Confirm page builder of record: ☐ Elementor only  ☐ WPBakery only  ☐ Both required
- [ ] Confirm Jetpack: ☐ Keep required modules only  ☐ Keep as-is  ☐ Evaluate removal
- [ ] Guidance on **7,383 awaiting-processing orders**: ☐ Real backlog to process  ☐ Historical/safe to archive-status strategy  ☐ Needs investigation first
- [ ] Preferred change window / blackout dates: ______________________
- [ ] Staging available? ☐ Yes  ☐ No (production maintenance window required)
- [ ] Host access for Redis / PHP version change available? ☐ Yes  ☐ No / need host ticket

**Authorized approver name:** ______________________  
**Signature / email approval:** ______________________  
**Date:** ______________________

---

## 10. Immediate Next Step After Approval

1. Take verified backup.  
2. Build or refresh staging.  
3. Start Phase B on staging (PHP + updates + cron health).  
4. Re-test checkout/tax/shipping.  
5. Deploy approved changes to production in a controlled window.  
6. Send completion report with metrics and remaining optional improvements.

---

## Appendix A — Plugin / Stack Notes Observed

Notable active/stack components relevant to performance:
- WooCommerce + WooCommerce-related integrations (AvaTax, Flexible Shipping, Mailchimp, import/export, search)
- Elementor + Elementor Pro (Hello Elementor theme)
- Jetpack (+ Jetpack Boost present)
- WP Super Cache
- Analytics/tagging (e.g. GTM / Meta-related Woo extensions)
- Query Monitor (should be off in normal production use)
- WPBakery present (confirm necessity alongside Elementor)

## Appendix B — Security / Access Note

Credentials used for this review should be rotated after the engagement window, and access should be limited to named technical staff. This proposal intentionally excludes passwords and private access details.

---

*End of proposal — ready for client review and written approval to proceed.*
