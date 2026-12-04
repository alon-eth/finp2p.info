# Architecture page for finp2p.info (added 2026-12-03). exec'd by build.py after security.py.
# Source: two implementation overviews shared with finp2p.info by the implementation team on 2026-12-03
# (a 19-page tech overview and a one-page integration comparison). Not public documents, so cited unlinked.
# At the team's request the page describes "a FinP2P implementation" and does not name the vendor.
# Firms named in those decks that have no public source on this site are deliberately left out.
ARCH_SRC={'title':'FinP2P implementation overview and integration comparison','pub':'FinP2P implementation team, shared with finp2p.info','date':'2026-12'}
ACITE='<span class="ref" title="FinP2P implementation overview and integration comparison, shared with finp2p.info, December 2026">Implementation overview 2026</span>'

def ring(cx,cy,r,n,hub):
    pts=[(cx+r*math.cos(2*math.pi*i/n-math.pi/2),cy+r*math.sin(2*math.pi*i/n-math.pi/2)) for i in range(n)]
    s=''
    if hub:
        s+=''.join(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="var(--accent)" stroke-width="2"/>' for x,y in pts)
        s+=f'<rect x="{cx-38}" y="{cy-15}" width="76" height="30" rx="6" fill="var(--ink)"/><text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--ground)">Router</text>'
    else:
        s+=''.join(f'<line x1="{pts[i][0]:.1f}" y1="{pts[i][1]:.1f}" x2="{pts[j][0]:.1f}" y2="{pts[j][1]:.1f}" stroke="var(--faint)" stroke-width="1"/>' for i in range(n) for j in range(i+1,n))
    s+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="var(--paper)" stroke="{"var(--accent)" if hub else "var(--muted)"}" stroke-width="2"/>' for x,y in pts)
    return s
P2P_SVG=f'''<figure class="pfig"><svg viewBox="0 0 760 330" role="img" aria-labelledby="ppt ppd"><title id="ppt">Point to point versus one Router</title><desc id="ppd">Eight endpoints wired point to point need 28 integrations. Through one Router they need 8 connectors. Adding a ninth endpoint costs 8 more integrations point to point, or 1 more connector.</desc>
<g font-family="var(--sans)">{ring(190,150,105,8,False)}{ring(570,150,105,8,True)}
<text x="190" y="292" text-anchor="middle" font-size="14" font-weight="600">Point to point</text><text x="190" y="312" text-anchor="middle" font-size="12.5" fill="var(--muted)">8 endpoints, 28 integrations to build and maintain</text>
<text x="570" y="292" text-anchor="middle" font-size="14" font-weight="600" fill="var(--accent)">One Router</text><text x="570" y="312" text-anchor="middle" font-size="12.5" fill="var(--muted)">8 endpoints, 8 connectors, shared across the industry</text></g></svg>
<figcaption><b>Adding one more endpoint:</b> point to point, 8 more integrations; through a Router, 1 more connector. Point-to-point work grows with the square of the endpoints (n × (n − 1) ÷ 2); connectors grow one for one.</figcaption></figure>'''

STACK=f'''<div class="stk">
<div class="stk-row"><span class="stk-lab">Applications</span><span class="chip">Repo</span><span class="chip">Collateral</span><span class="chip">Issuance</span><span class="chip">Trading</span><span class="chip">Payments</span><span class="chip dash">Your own apps</span></div>
<div class="stk-link">one API · business logic written once</div>
<div class="stk-core"><b>Your Router</b><span>Intent-based orchestration</span><span>Chain-agnostic</span><span>Need-to-know privacy</span></div>
<div class="stk-three">
<div><div class="stk-link">connectors · standard interface</div><div class="stk-box"><span class="stk-lab">Chains</span><p>Settlement on public and private chains, often through key-management and custody technology.</p><span class="chip">Ethereum and L2s</span><span class="chip">Canton</span><span class="chip">Besu</span><span class="chip">Solana</span><span class="chip dash">Other chains</span></div></div>
<div><div class="stk-link">connectors · standard interface</div><div class="stk-box"><span class="stk-lab">Legacy systems</span><p>No rip and replace.</p><span class="chip">SWIFT</span><span class="chip">FIX</span><span class="chip">Core banking</span><span class="chip">Books and records</span><span class="chip">Payment systems</span><span class="chip">Collateral and risk</span><span class="chip dash">Internal ledgers</span></div></div>
<div><div class="stk-link">FinP2P · to other Routers</div><div class="stk-box"><span class="stk-lab">Counterparties</span><p>Each running its own Router.</p><span class="chip">CSDs and transfer agents</span><span class="chip">Banks and dealers</span><span class="chip">Custodians</span><span class="chip">Asset managers</span><span class="chip">Trading venues</span><span class="chip">Data providers</span></div></div>
</div></div>'''

TRAD=[('Connecting to a new chain, token standard or smart contract','Months','Days with an existing connector. Weeks to add a completely new chain, which then serves every Router on the network; applications keep working unchanged.','A new chain (Arc) added for all network users in 2 weeks'),
 ('Connecting to a venue or counterparty','Months, repeated for every use case, plus long discussions with the other side','Days if they run a Router, weeks if they do not. One integration serves every use case.','40+ participants connected in a margin sandbox in weeks'),
 ('Connecting to legacy networks and platforms','Months','Days with an existing connector (SWIFT, FIX, Bloomberg). Otherwise a standard integration once, which then becomes a connector for everyone.','Bloomberg, DTCC and SWIFT connected with no bilateral integration'),
 ('Connecting to a new custody provider','Months','Days with an existing connector, weeks if not.','Ready-made connectors to most custody providers'),
 ('Building a new multi-chain, multi-party use case','9+ months, plus long discussions with the other side','Days with a ready-made application (repo, margin, treasury). Months to build a new one.','Margin solution added in 3 months'),
 ('Privacy','Built separately for each chain','Need-to-know privacy across all chains and counterparties.','Need-to-know privacy delivered across Canton and Besu'),
 ('Maintaining all of the above','Grows exponentially with every new connection','Provided as a service, growing linearly with connectors.','')]
TRAD_TBL='<div class="tbl stack"><table><colgroup><col style="width:22%"><col style="width:20%"><col style="width:36%"><col style="width:22%"></colgroup><thead><tr><th></th><th>Traditional integration</th><th>Through a FinP2P Router</th><th>Track record</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{html.escape(a_)}</b></td><td data-th="Traditional">{html.escape(b_)}</td><td data-th="Through a Router">{html.escape(c_)}</td><td data-th="Track record" class="fn" style="color:var(--accent)">{html.escape(d_)}</td></tr>' for a_,b_,c_,d_ in TRAD)+'</tbody></table></div>'

OPS_A=[('Create / bind','Create an asset, or bind an existing token to its asset profile.'),('Issue / mint','Create units against the issuer\'s record.'),('Whitelist','Approve the accounts allowed to hold the asset.'),('Transfer','Move a holding between accounts on the ledger.'),('Redeem / burn','Retire the token when the position closes.'),('Get balance','Read a position, normalised to the asset profile.')]
OPS_S=[('Hold / release / revert','Lock a position until the other leg arrives, then release or revert it.'),('Swap','Exchange both legs on one ledger in a single step.'),('Move','Move an asset between chains, keeping one asset profile.'),('Approve plan','Check and sign the plan, then each instruction before it runs.'),('Operation status','Report each step\'s progress so the plan can advance.')]
def opgrid(ops): return '<div class="opg">'+''.join(f'<div class="op"><b>{html.escape(n)}</b><span>{html.escape(d_)}</span></div>' for n,d_ in ops)+'</div>'
PATTERNS=[('Atomic swap','Approve plan → Swap','Both legs on one chain'),('Escrow DvP','Approve plan → Hold → Transfer → Release','Legs on different chains'),('Move, then swap','Approve plan → Move → Swap','The asset moves to the cash chain first'),('HTLC','Approve plan → Hold on both → Release on each','Each party reaches the other\'s chain'),('DvP against fiat','Approve plan → Hold → proof of payment → Release','Cash on SWIFT or another legacy rail'),('Repo','Escrow DvP, opened, then reversed at maturity','Two legs, one agreement')]
PAT_TBL='<div class="tbl stack"><table><thead><tr><th>Pattern</th><th>Steps</th><th>When</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a_}</b></td><td data-th="Steps"><code>{html.escape(b_)}</code></td><td data-th="When">{html.escape(c_)}</td></tr>' for a_,b_,c_ in PATTERNS)+'</tbody></table></div>'

DEPLOY=[('Managed, standard','The provider\'s cloud','Dedicated namespace and database','Getting to production quickly'),('Managed, enterprise','The provider\'s cloud, one account per customer','Dedicated account, VPC, storage and network','Enterprise isolation'),('On-premises','Your Kubernetes: EKS, GKE, AKS or OpenShift','Everything inside your perimeter','Firms that need full control'),('Seats for your counterparties','Standard managed Routers','A Router per counterparty, provisioned in one click by API or UI','Bringing your counterparties onto the network')]
DEP_TBL='<div class="tbl stack"><table><thead><tr><th>Option</th><th>Where it runs</th><th>Isolation</th><th>Best for</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a_}</b></td><td data-th="Where it runs">{b_}</td><td data-th="Isolation">{c_}</td><td data-th="Best for">{d_}</td></tr>' for a_,b_,c_,d_ in DEPLOY)+'</tbody></table></div>'

QS8=[('Scalability','Integration effort stops multiplying. Each new chain, partner or application adds reach to everything already connected.'),('Composability','New products reuse what you already run: intents, connectors, profiles and counterparties. A margin agreement can trigger repo trades.'),('Security and privacy','Compute, sensitive data and signing authority stay inside your perimeter. Only the parties to a trade see it.'),('Control and liability','Each institution runs its own Router, so failures stay local and liability maps to legal entities.'),('Legacy integration','Tokenized workflows run alongside existing systems; connectors bring those systems into the same flows.'),('Reach and liquidity','Connected institutions become counterparties for your applications, across chains and jurisdictions.'),('AI readiness','Agents work from consistent data and pre-agreed intents, and the Router controls what any automated process can do.'),('Commercials','New use cases share the same Router and connections, so cost follows what you build, not how many parties you connect.')]
Q8_HTML='<div class="cards">'+''.join(f'<div class="card"><div class="eyebrow" style="margin-bottom:4px">{i+1:02d}</div><h3>{html.escape(t)}</h3><p>{html.escape(d_)}</p></div>' for i,(t,d_) in enumerate(QS8))+'</div>'

ACSS='''<style>.stk{margin:20px 0;display:grid;gap:8px}.stk-row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:12px 14px}.stk-lab{font:600 11px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-right:6px;display:block}.stk-row .stk-lab{display:inline}
.stk .chip{display:inline-block;font-size:12.5px;padding:4px 9px;border:1px solid var(--line);border-radius:999px;color:var(--ink);background:var(--ground);margin:2px 2px 2px 0}.stk .chip.dash{border-style:dashed;color:var(--muted)}
.stk-link{font:500 11.5px var(--mono);color:var(--accent);text-align:center;margin:2px 0}.stk-core{background:var(--ink);color:var(--ground);border-radius:10px;padding:14px;text-align:center;display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}.stk-core b{font:500 20px var(--serif);width:100%}.stk-core span{font-size:12.5px;border:1px solid color-mix(in srgb,var(--ground) 35%,transparent);border-radius:999px;padding:3px 10px}
.stk-three{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr))}.stk-box{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:12px 14px;height:calc(100% - 22px)}.stk-box p{font-size:13px;margin:2px 0 8px}
.flow3{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));margin:18px 0}.flow3 .card{position:relative}.flow3 .card .out{font:500 11.5px var(--mono);color:var(--accent);display:block;margin-bottom:6px}.flow3 .card.dark{background:var(--ink);border-color:var(--ink)}.flow3 .card.dark h3,.flow3 .card.dark p{color:var(--ground)}
.opg{display:grid;gap:8px;grid-template-columns:repeat(auto-fit,minmax(min(170px,100%),1fr));margin:10px 0 18px}.op{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:10px 12px}.op b{display:block;color:var(--ink);font-size:14px}.op span{font-size:13px;color:var(--muted)}
.sm{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:14px 0}.sm span{border:1px solid var(--accent);border-radius:8px;padding:6px 10px;font-size:13px;background:var(--paper)}.sm span.end{border-style:dashed;border-color:var(--line);color:var(--muted)}.sm i{font-style:normal;color:var(--faint);font-size:12px}
</style>'''

arch_page=f'''<main class="page wide" style="max-width:1080px"><div class="eyebrow">Architecture</div>
<h1>Inside a FinP2P implementation.</h1>
<p class="lede">Every institution going into tokenized markets needs an orchestration layer for that business. The real question is which architecture to choose. This page walks through how a FinP2P implementation is built: one Router per institution, intents instead of raw transactions, connectors that give every ledger the same operations, and a shared data model, so an institution integrates once and reaches the whole market.</p>
<nav class="toc" aria-label="On this page"><a href="#problem">The problem</a><a href="#choice">One chain or many</a><a href="#once">Integrate once</a><a href="#intents">Intents</a><a href="#profiles">Profiles</a><a href="#connectors">Connectors</a><a href="#data">Data services</a><a href="#repo">Repo, step by step</a><a href="#deploy">Deployment</a><a href="#resilience">Security and resilience</a><a href="#compare">Traditional vs FinP2P</a><a href="#questions">Eight questions</a></nav>

<h2 id="problem">Tokenization is fragmenting. The work multiplies.</h2>
<p>Every market participant sits in the middle of four moving parts: <strong>legacy platforms</strong> (ledgers, FIX, SWIFT, operations and risk systems), <strong>blockchains</strong> (public, private and hybrid, with new ones launching), <strong>counterparties</strong> (each with its own platforms and workflows) and <strong>applications</strong> (issuance, trading, collateral, custody and payments). Wire them up one by one and the work grows as n × n × n × n.</p>
{P2P_SVG}

<h2 id="choice">One chain or many</h2>
<div class="twol"><div class="card"><h3>Build it all on one chain</h3><p>Move every asset to one blockchain and every counterparty onto the same rails. It locks liquidity on one chain, forces counterparties to migrate, creates new silos rather than liquidity, and bets the business on one network.</p></div><div class="card" style="border-color:var(--accent)"><h3>An open orchestration layer</h3><p>Applications sit above any chain and reach every asset, counterparty and venue where it already is. Any asset on any chain; counterparties connect instead of migrating; open to every venue, custodian and cash rail; business logic written once and settled on any chain.</p></div></div>

<h2 id="once">Integrate once. Connect everything.</h2>
<p>The Router is the one thing an institution integrates. Connections run peer to peer with no shared runtime, so the institution keeps control of what is shared and with whom.</p>
{STACK}

<h2 id="intents">State the intent. The Routers plan how it settles.</h2>
<p>Parties sign what they want. Their Routers deliver it, with a proof at every step.</p>
<div class="flow3"><div class="card"><span class="out">output · signed intent</span><h3>1. Express intent</h3><p>Parties agree the trade and sign it. No raw transactions, no chain logic.</p></div><div class="card dark"><span class="out">output · signed plan</span><h3>2. Routers agree the plan</h3><p>The Routers co-sign a plan that fixes the wallets, the smart contracts and the settlement method.</p></div><div class="card"><span class="out">output · a proof per step</span><h3>3. Connectors execute</h3><p>Each instruction runs on its ledger and returns a proof.</p></div></div>
<p>An escrow-based delivery versus payment, for example, runs as <strong>approve plan</strong> (all parties sign) → <strong>hold asset</strong> → <strong>transfer cash</strong> → <strong>release asset</strong>, with a proof at each step. The plan fits the assets on any technology: a single swap when both legs are on one chain, move-then-swap when they are on different chains, or escrow.</p>
<h3 style="margin-top:26px">Two kinds of intent</h3>
<div class="twol"><div class="card"><h3>Transactional: a trade, settled once</h3><p>Intent → signed plan → settled. Well-known flows with a start and an end: subscription and redemption DvP, buy and sell, repo, payment versus payment, private offers.</p></div><div class="card"><h3>Agreement: a standing relationship</h3><p>The rulebook of a master agreement, written as code: which triggers may occur, who may assert them, and what each one means. All parties co-sign it once. A trigger is admitted or refused by the rulebook and produces a new shared state, which can launch transactional intents. One state, zero reconciliation.</p></div></div>
<p>Margin is the worked example. Every margin rule is signed by all parties up front; the Routers run the agreement and refuse any event that breaks a rule.</p>
<div class="sm" aria-label="Margin agreement states"><span>Proposed</span><i>all parties consent →</i><span>Allocating</span><i>vaults provisioned →</i><span>Active</span><i>margin call filed ⇄ all calls answered</i><span>Report processing</span><i>→</i><span class="end">Closed (close-out)</span><span class="end">Defaulted</span></div>
<p class="fn">The ISDA and GDF industry sandbox ran this model with 40+ firms; see the <a href="/institutions/">institutions page</a> for the publicly named participants.</p>

<h2 id="profiles">Investors and assets share one data model</h2>
<p>Investors and assets are modelled as <strong>profiles</strong>: their data in any schema, permissioned with the counterparties the owner chooses. Each Router has its own cryptographic identity and signs every message it sends, so everything is verifiable at the source.</p>
<div class="twol"><div class="card"><h3>Investor profile: who owns and trades</h3><p>A profile, like a decentralised identifier, holding permissioned data in any schema, with accounts under a finID that map to an address or account on each ledger: a Canton address, an Ethereum address, a CSD account. One investor, one profile, every account on every ledger.</p></div><div class="card"><h3>Asset profile: what moves</h3><p>The financial instrument (by ISIN), with data from many sources and its ledger representations identified by CAIP-19: on Canton for tri-party collateral, on Ethereum for public markets and DeFi, at a CSD for traditional holders. Each representation gets its own identifier and trade options. Balances roll up to the instrument across every ledger, in one view.</p></div></div>
<p>Define it once, and every application and counterparty works from the same model.</p>

<h2 id="connectors">Connectors give every ledger the same operations</h2>
<p>Each connector turns its ledger or key manager into the same standard operations. The orchestration plan combines them into the flow each trade needs.</p>
<h3 style="margin-top:22px">Asset operations: what can happen to a tokenized asset</h3>{opgrid(OPS_A)}
<h3>Settlement operations: how a trade completes</h3>{opgrid(OPS_S)}
<h3>How plans compose them</h3>{PAT_TBL}
<p class="fn">Connectors available out of the box include Canton (JSON API), DTCC (deposit plugin), and Ethereum through an MPC wallet provider or a plain EVM RPC.</p>
<div class="note"><strong>Example: a DTCC connector.</strong> DTCC member firms reach DTCC's Tokenization Service and Collateral AppChain from their own Router, with no changes on DTCC's side. Applications use the same API as for any other ledger; the connector, running at the member firm, handles DTCC's own access scheme (a user login delegated to the connector's service account), wallet onboarding, moves and balances, and locking or releasing repo baskets and margin accounts. Keys and signing stay with the member firm's custody.</div>

<h2 id="data">Integrated data services</h2>
<p>Data providers and rating agencies connect once: pricing, reference data, ratings, FX, per-asset KYC. Each implements the adapter API once and publishes a catalogue of what it covers. Providers send signed entries, scheduled or live, and the Router checks each signature (source, identifier, data type, timestamp) before accepting or rejecting the entry. Data rules map an ISIN or CAIP-19 identifier to a provider and data type.</p>
<p>Applications inside the institution's perimeter use the attested data for pricing, collateral eligibility, risk and books and records, and smart contracts can use the same data on-chain. Counterparty Routers receive it only where a rule names them; nothing is shared by default. A new data category goes live as soon as its schema is published to the FinP2P registry, with no release and no change to the specification.</p>

<h2 id="repo">Repo, step by step</h2>
<p>Trading, collateral, cash and custody platforms each integrate with their own Router, and intraday repo settles by the minute, at more than $5 billion a month per the implementation overview. One repo is signed once and settles in two legs:</p>
<ol class="steps">
<li><strong>Plan approval.</strong> All parties sign.</li>
<li><strong>Opening leg.</strong> Await the start date → hold (earmark the collateral) → transfer cash to the borrower → release the collateral to the lender.</li>
<li><strong>Maturity leg.</strong> Await maturity → hold (earmark the collateral) → transfer cash plus interest back → release the collateral to the borrower.</li>
</ol>
<p>If a transfer fails, the hold rolls back. Every step returns a proof.</p>
<h3 style="margin-top:22px">Who settles: two bond-for-cash examples</h3>
<div class="twol"><div class="card"><h3>Both legs on Canton</h3><p>Seller and buyer each agree the plan with the venue's Router, then allocate their leg on Canton (both legs locked, owners unchanged). The venue settles both in one transaction: bond to buyer, cash token to seller. Every step returns a receipt.</p></div><div class="card"><h3>Bond on Canton, cash on another ledger</h3><p>The seller allocates the bond on Canton. The buyer pays on the cash ledger (a bank rail, an EVM chain or a payment system), which the venue is not part of. The venue releases the bond on proof of payment.</p></div></div>
<p class="fn">Rollback: before the deadline the venue cancels; after it, each owner withdraws its allocation.</p>

<h2 id="deploy">Run your own Router, or run it for your network</h2>
<p>Every option runs the same Router, API and connectors. The institution chooses where it runs and who runs it.</p>
{DEP_TBL}

<h2 id="resilience">Built to run inside a regulated institution</h2>
<p><strong>The institution's data stays with it.</strong> Only cryptographic proofs cross the network; proprietary data and compute stay under the institution's control.</p>
<div class="twol"><div class="card"><h3>Security controls</h3><dl class="terms" style="grid-template-columns:minmax(110px,150px) 1fr;font-size:14px"><dt>Encryption and keys</dt><dd>AES-256, TLS 1.2+, bring your own key, HSM or KMS</dd><dt>Zero trust</dt><dd>Managed devices, MDM, MFA, least privilege</dd><dt>Threat detection</dt><dd>Threat intelligence, EDR, cloud posture management, real-time alerting</dd><dt>Isolation</dt><dd>Dedicated accounts; separate dev, UAT and production</dd><dt>Assurance</dt><dd>Annual penetration test, vulnerability scanning, secure development lifecycle, GDPR, a data protection officer</dd></dl><p class="fn">Certifications cited: ISO 27001, ISO 27017, SOC 2 Type II. For where the network is heading on cryptography, see <a href="/security/">post-quantum security</a>.</p></div>
<div class="card"><h3>When something breaks</h3><dl class="terms" style="grid-template-columns:1fr;gap:2px;font-size:14px"><dt>A node or availability zone</dt><dd style="margin-bottom:8px">The managed service runs active-active across availability zones, so losing one is absorbed inside the region.</dd><dt>A whole region</dt><dd style="margin-bottom:8px">Failover to another region, tested in quarterly drills. Plans resume from their last completed step, already final on its ledger.</dd><dt>A step that fails mid-plan</dt><dd style="margin-bottom:8px">The plan halts on the failing instruction. It retries once the cause is cleared, or reverts to its agreed starting position.</dd><dt>A counterparty, ledger or rail</dt><dd>No central hub, so one member being down stops only the trades that need it. Held assets stay held until the plan completes or the agreed rollback runs.</dd></dl></div></div>

<h2 id="compare">Traditional integration vs a FinP2P Router</h2>
<p>Each institution operates its own Router, on-premises or as a managed service. It connects once to blockchains, custody, legacy platforms and counterparties, and the cost of every connector is shared across the industry rather than rebuilt by each institution.</p>
{TRAD_TBL}
<p class="fn">Timeframes are indicative and depend on the institution, the connector and the counterparty. Track-record items are as reported by the implementation team. {ACITE}</p>

<h2 id="questions">Eight questions that decide the architecture</h2>
<p>How the open multi-chain approach answers each one.</p>
{Q8_HTML}
<blockquote class="pq1">An orchestration layer is a critical architecture layer for every financial institution going into tokenized markets at scale.</blockquote>
<p><a class="btn primary" href="/how-it-works/">How it works, in three diagrams</a> <a class="btn" href="/privacy/">Need-to-know privacy</a> <a class="btn" href="/developers/">Build on it</a></p>
<p class="fn">Source: FinP2P implementation overview and integration comparison, shared with finp2p.info in December 2026. {ACITE}</p>
<div class="note">finp2p.info is independent. Alon Goren is on the board of Ownera, the company behind FinP2P, and Draper Goren Holm, a fund he manages, is an Ownera investor. Nothing here is investment advice.</div>
</main>'''
write('/architecture/',chrome('/architecture/','Inside a FinP2P implementation','How a FinP2P implementation is built: one Router per institution, intent-based orchestration, connectors with standard operations, shared investor and asset profiles, data services, deployment options and resilience.',arch_page,extra_head=PCSS+ACSS,wide=True,og_type='article',
    extra_ld=[{"@type":"TechArticle","@id":SITE+"/architecture/#article","headline":"Inside a FinP2P implementation","author":{"@id":SITE+"/#publisher"},"publisher":{"@id":SITE+"/#publisher"},"datePublished":"2026-12-03","dateModified":TODAY,"mainEntityOfPage":SITE+"/architecture/","about":["FinP2P","orchestration layer","tokenization","delivery versus payment","repo"]}]))

ARCH_SRC_HTML=f'<h2>Architecture source</h2><p>The <a href="/architecture/">architecture page</a> summarises a non-public document: {ARCH_SRC["title"]}, {ARCH_SRC["pub"]}, {ARCH_SRC["date"]}. Track-record claims on that page are as reported by the implementation team and are labelled as such.</p>'
ARCH_CARD='<a class="card" href="/architecture/"><h3>Inside an implementation</h3><p>One Router per institution, intents instead of raw transactions, connectors that give every ledger the same operations, and why integrating once beats point to point.</p></a>\n'
ARCH_CHANGES=[{"date":"2026-12-03","kind":"site","title":"New: inside a FinP2P implementation","body":"A new architecture page: why point-to-point integration compounds, the Router stack, transactional and agreement intents, investor and asset profiles, standard connector operations and settlement patterns, data services, a repo walked through step by step, deployment options, security and resilience, and traditional integration compared with a FinP2P Router.","link":"/architecture/"}]
ARCH_LLMS=f'- {SITE}/architecture/ : inside a FinP2P implementation: Router stack, intents (transactional and agreement), profiles, connector operations and settlement patterns, data services, repo walkthrough, deployment, resilience, traditional vs Router integration\n'
