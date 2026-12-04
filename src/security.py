# Post-quantum security page for finp2p.info (added 2026-12-03). exec'd by build.py after privacy.py.
# Summarizes Ownera's PUBLIC spec page. It is a PROPOSED revision with no deployment dates: never describe
# any of it as live. Re-check the Ownera page when it changes status.
SEC_URL='https://finp2p.atlassian.net/wiki/spaces/FINP2P/pages/1844805633/FinP2P+Security+and+Post-Quantum+Cryptography'
SEC_DATE='2026-12-03'
SEC_SOURCES={
 'ownera-pqc':{'title':'FinP2P Security and Post-Quantum Cryptography (proposed specification revision)','pub':'Ownera, FinP2P documentation','date':SEC_DATE,'url':SEC_URL},
 'fips-203':{'title':'FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)','pub':'NIST','date':'2024-08','url':'https://csrc.nist.gov/pubs/fips/203/final'},
 'fips-204':{'title':'FIPS 204: Module-Lattice-Based Digital Signature Standard (ML-DSA)','pub':'NIST','date':'2024-08','url':'https://csrc.nist.gov/pubs/fips/204/final'},
 'fips-205':{'title':'FIPS 205: Stateless Hash-Based Digital Signature Standard (SLH-DSA)','pub':'NIST','date':'2024-08','url':'https://csrc.nist.gov/pubs/fips/205/final'},
}
def sref(ids):
    return ''.join(f'<a class="ref" href="{SEC_SOURCES[r]["url"]}" target="_blank" rel="noopener" title="{html.escape(SEC_SOURCES[r]["title"])}">{html.escape(SEC_SOURCES[r]["pub"].split(",")[0])} {SEC_SOURCES[r]["date"][:4]}</a>' for r in ids)
OSRC=sref(['ownera-pqc'])

SEC_CARD='<a class="card" href="/security/"><h3>Post-quantum security</h3><p>Ownera\'s proposed plan to move FinP2P to quantum-safe cryptography, layer by layer, without changing anyone\'s identity. Explained, with what is proposed and what is not.</p></a>\n'

THREATS=[('Harvest now, decrypt later','Record encrypted traffic today and decrypt it once a quantum computer can break the key exchange that protected it.','Post-quantum key exchange on every Router-to-Router connection'),
 ('Message forgery','Work out a Router\'s private key from its public key and sign messages as that Router.','A post-quantum signature on every message'),
 ('Identity takeover','Work out the private key behind an institution\'s FinID, which is public by design, and act as that institution.','Post-quantum keys bound to the FinID, or a post-quantum-native FinID'),
 ('Rewriting the record','Forge a classical signature on an old receipt to dispute or invent a past trade.','Periodic post-quantum re-signing of archived receipts'),
 ('Downgrade','Strip the post-quantum signature off a message, or force a connection back to classical key exchange.','Strict negotiation rules: a missing post-quantum signature is a failure, not a fallback'),
 ('Ledger-level forgery','Forge a transaction signature on the blockchain or ledger where an asset lives.','Left to each ledger and custody provider, which can migrate without touching applications')]
THREAT_TBL='<div class="tbl stack"><table><thead><tr><th>Threat</th><th>What an attacker could do</th><th>The spec\'s answer</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a_}</b></td><td data-th="Attack">{html.escape(b_)}</td><td data-th="Defence">{html.escape(c_)}</td></tr>' for a_,b_,c_ in THREATS)+'</tbody></table></div>'

MODES=[('Connections','Today\'s elliptic curve plus ML-KEM','ML-KEM alone'),
 ('Signatures','Both: ECDSA, then ML-DSA ("DUAL")','ML-DSA alone, or with a second post-quantum algorithm'),
 ('Identity','Existing FinID with a post-quantum key bound to it','A post-quantum-native FinID, or an existing one with its classical key retired')]
MODE_TBL='<div class="tbl stack"><table><thead><tr><th>Layer</th><th>Hybrid (default)</th><th>Post-quantum only (by policy)</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a_}</b></td><td data-th="Hybrid">{html.escape(b_)}</td><td data-th="Post-quantum only">{html.escape(c_)}</td></tr>' for a_,b_,c_ in MODES)+'</tbody></table></div>'

LEVELS=[('0','Classical','Today: classical TLS, ECDSA signatures, version 1 FinIDs.'),
 ('1','PQ connections','Post-quantum key exchange on TLS 1.3. Protects data in flight.'),
 ('2','Agile','Labels every signature with its algorithm, reads signature sets, publishes its capabilities.'),
 ('3','PQ signatures and identity','Signs with ML-DSA, verifies bound keys and post-quantum FinIDs, re-signs old receipts.'),
 ('4','PQ required','Rejects any connection or message without post-quantum protection.')]
bars=''
for i,(n,t,_) in enumerate(LEVELS):
    x=24+i*146; h=46+i*34; y=230-h
    fill='var(--ground)' if i==0 else 'var(--accent-soft)'; stroke='var(--line)' if i==0 else 'var(--accent)'
    bars+=f'<rect x="{x}" y="{y}" width="134" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{1 if i==0 else 2}"/><text x="{x+12}" y="{y+26}" font-size="22" font-weight="600" fill="{"var(--muted)" if i==0 else "var(--accent)"}">{n}</text><text x="{x+12}" y="{y+46}" font-size="12.5" font-weight="600">{html.escape(t)}</text>'
LADDER=f'''<figure class="pfig"><svg viewBox="0 0 760 290" role="img" aria-labelledby="lvt lvd"><title id="lvt">FinP2P post-quantum conformance levels</title><desc id="lvd">Five cumulative levels from 0, classical, to 4, post-quantum required. Hybrid mode works at every level; post-quantum-only mode needs level 3 or above.</desc>
<g font-family="var(--sans)">{bars}
<line x1="24" y1="252" x2="740" y2="252" stroke="var(--line)"/><text x="24" y="274" font-size="12.5" fill="var(--muted)">Hybrid mode works at every level</text>
<path d="M316,244 L740,244" stroke="var(--accent)" stroke-width="3"/><text x="740" y="274" font-size="12.5" text-anchor="end" fill="var(--accent)" font-weight="600">post-quantum only: levels 3 and 4</text></g></svg>
<figcaption><b>Five cumulative levels.</b> Each Router declares the level it supports, and each level includes everything below it. Institutions move one level at a time, on their own schedule. Drawn from Ownera's proposed specification. {OSRC}</figcaption></figure>'''
LEVEL_LIST='<dl class="terms">'+''.join(f'<dt>Level {n}: {html.escape(t)}</dt><dd>{html.escape(d_)}</dd>' for n,t,d_ in LEVELS)+'</dl>'

CLASSES=[('Protocol messages, capability lists, key bindings','Routers','ECDSA secp256k1','ML-DSA-65 or ML-DSA-87, hybrid or alone','The institution, through its signature policy'),
 ('Asset transactions (hash-list template)','Routers, and ledgers that accept it','ECDSA secp256k1 over SHA3-256','ML-DSA over the same hash list, with a FinID-bound key','The institution, once the asset\'s ledger supports it'),
 ('Asset transactions (EIP-712 template)','Smart contracts','ECDSA secp256k1','Whatever the chain adopts','The chain'),
 ('Native ledger transactions','The ledger','Per ledger','Per ledger roadmap','The ledger and the custody provider')]
CLASS_TBL='<div class="tbl stack"><table><thead><tr><th>Signature</th><th>Checked by</th><th>Today</th><th>Post-quantum path</th><th>Who decides</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{html.escape(r[0])}</b></td>'+''.join(f'<td data-th="{h_}">{html.escape(v)}</td>' for h_,v in zip(['Checked by','Today','Post-quantum path','Who decides'],r[1:]))+'</tr>' for r in CLASSES)+'</tbody></table></div>'

ALGS=[('ECDSA_SECP256K1','Classical','33 bytes','64 or 65 bytes','Today\'s default'),
 ('ML_DSA_65','FIPS 204','1,952 bytes','3,309 bytes','Baseline post-quantum'),
 ('ML_DSA_87','FIPS 204','2,592 bytes','4,627 bytes','High assurance'),
 ('SLH_DSA_SHA2_128S','FIPS 205','32 bytes','7,856 bytes','Hash-based reserve, for governance and archives only')]
ALG_TBL='<div class="tbl stack"><table><thead><tr><th>Signature algorithm</th><th>Standard</th><th>Public key</th><th>Signature</th><th>Role</th></tr></thead><tbody>'+''.join(f'<tr><td><code>{a_}</code></td><td data-th="Standard">{b_}</td><td data-th="Public key">{c_}</td><td data-th="Signature">{d_}</td><td data-th="Role">{html.escape(e_)}</td></tr>' for a_,b_,c_,d_,e_ in ALGS)+'</tbody></table></div>'
GROUPS=[('X25519MLKEM768','0x11EC','Hybrid','Must'),('SecP256r1MLKEM768','0x11EB','Hybrid','Should'),('SecP384r1MLKEM1024','0x11ED','Hybrid','Should; must for high assurance'),('MLKEM768','0x0201','Post-quantum only','Should'),('MLKEM1024','0x0202','Post-quantum only','Should; must for high assurance')]
GRP_TBL='<div class="tbl stack"><table><thead><tr><th>TLS 1.3 key-exchange group</th><th>Code</th><th>Mode</th><th>Requirement</th></tr></thead><tbody>'+''.join(f'<tr><td><code>{a_}</code></td><td data-th="Code"><code>{b_}</code></td><td data-th="Mode">{c_}</td><td data-th="Requirement">{d_}</td></tr>' for a_,b_,c_,d_ in GROUPS)+'</tbody></table></div>'

sec_page=f'''<main class="page wide" style="max-width:1080px"><div class="eyebrow">Post-quantum security</div>
<h1>Getting FinP2P ready for quantum computers.</h1>
<p class="lede">A large enough quantum computer would break the elliptic-curve cryptography that most of finance, and every major blockchain, relies on today. On 3 December 2026 Ownera published a proposed revision to the FinP2P specification that sets out how the network moves to post-quantum cryptography: layer by layer, institution by institution, without changing anyone's identity. This page explains it in plain terms, with the technical detail at the end.</p>
<div class="note"><strong>Proposed, not live.</strong> Ownera labels this a proposed specification revision. It defines what a Router supports through declared levels and gives no deployment dates, so nothing here means FinP2P runs post-quantum cryptography in production today. Ownera's page is the authoritative text. {OSRC}</div>
<nav class="toc" aria-label="On this page"><a href="#why">Why now</a><a href="#threats">The threats</a><a href="#what">What changes</a><a href="#modes">Hybrid or post-quantum only</a><a href="#levels">Five levels</a><a href="#migration">How the network moves</a><a href="#ledgers">Ledgers and custody</a><a href="#tech">Technical detail</a><a href="#read">Read more</a></nav>

<h2 id="why">Why now</h2>
<p>The threat is not only in the future. Encrypted traffic recorded today can be stored and decrypted later, once a quantum computer can break the key exchange that protected it. Security people call this <strong>harvest now, decrypt later</strong>. For trade data that has to stay confidential for years, the clock is already running.</p>
<blockquote class="pq1">"Level 1 is the urgent step, because it is the only one that protects data already in flight today."<cite>Ownera, FinP2P Security and Post-Quantum Cryptography (proposed), December 2026</cite></blockquote>
<p>Signatures are a slower problem with a longer tail. Once classical signatures can be forged, anyone could impersonate a Router or an institution, or forge a receipt for a trade that happened years ago. The spec deals with both.</p>

<h2 id="threats">The threats it addresses</h2>
{THREAT_TBL}
<p class="fn">Per the spec, AES-256 and the hash functions FinP2P uses are not affected by known quantum attacks at these sizes. The problem is the public-key cryptography: key exchange and signatures. {OSRC}</p>

<h2 id="what">What changes</h2>
<p>The spec adds no new cryptography of its own. It uses only the three algorithms NIST standardised in August 2024, and fits them into extension points FinP2P already has. {sref(["fips-203","fips-204","fips-205"])}</p>
<ol class="steps">
<li><strong>Quantum-safe connections.</strong> Every Router-to-Router connection must be able to negotiate post-quantum key exchange (ML-KEM over TLS 1.3), by default in hybrid form alongside today's curves.</li>
<li><strong>Signatures that say what they are.</strong> Every signature names its algorithm, and each Router publishes a signed list of what it supports. Adding or retiring an algorithm becomes a registry change, not a new protocol version.</li>
<li><strong>Identity that survives.</strong> An institution's FinID does not change. Post-quantum keys are bound to it, with proof from the institution, from the new key and from a Governance Router. A new institution can instead take a post-quantum-native FinID from day one.</li>
<li><strong>Two signatures on every message.</strong> Requests, responses and receipts can carry a classical and a post-quantum signature together, or a post-quantum one alone. Older Routers read the classical signature and ignore the rest, so nobody is cut off.</li>
<li><strong>Evidence that stays provable.</strong> Routers periodically sign a summary (a Merkle root) of their past receipts with a post-quantum archive key. A receipt signed years ago can still be proven after classical signatures become forgeable.</li>
</ol>
<div class="twol"><div class="card"><h3>No silent downgrade</h3><p>If a Router says it supports a post-quantum algorithm, a message from it without a valid signature under that algorithm is rejected. In the spec's words, a stripped post-quantum signature "is therefore a verification failure, not a fallback." Dropping a post-quantum capability must itself be signed with the post-quantum key. {OSRC}</p></div><div class="card"><h3>Backward compatible</h3><p>New fields are additive. A message with no algorithm label is read as today's ECDSA signature, so Routers that have not upgraded keep working, and institutions can move one at a time. {OSRC}</p></div></div>

<h2 id="modes">Hybrid or post-quantum only</h2>
<p>Every layer has two modes. Hybrid pairs a classical algorithm with a post-quantum one, so security holds as long as either survives. Post-quantum only drops the classical part.</p>
{MODE_TBL}
<p>Hybrid works with every Router on the network and is the default for existing institutions. Post-quantum only works between Routers at level 3 or above. Each layer moves independently: an institution can protect its connections long before it changes how it signs.</p>

<h2 id="levels">Five levels, one step at a time</h2>
{LADDER}
{LEVEL_LIST}
<p>A <strong>high-assurance profile</strong> can be declared at level 3 or 4, using the larger parameter sets: ML-KEM-1024 for key exchange, ML-DSA-87 for signatures, and SHA-384 or SHA-512 for hashing.</p>

<h2 id="migration">How the network moves</h2>
<ol class="steps">
<li><strong>Every Router protects its connections (level 1).</strong> Independently, with no coordination. This is the urgent step.</li>
<li><strong>Every Router becomes agile (level 2).</strong> Labelled signatures and published capabilities.</li>
<li><strong>Governance goes first on signatures.</strong> Founding and Governance Routers, whose keys certify everyone else's, bind post-quantum keys first, then certify the bindings of institutions moving to level 3.</li>
<li><strong>Institutions go post-quantum only at their own pace,</strong> as their counterparties reach level 3.</li>
<li><strong>Governance sets a date.</strong> After it, level 4 applies network-wide: hybrid is still allowed, classical-only is not.</li>
</ol>
<p>The spec also covers the next change: when today's post-quantum algorithms need replacing, the same binding mechanism carries the successor, and a signature set can hold two post-quantum algorithms from different families during the changeover. No new protocol version needed.</p>

<h2 id="ledgers">What about ledgers and custody?</h2>
<p>FinP2P coordinates trades; it does not run the ledgers. Ledgers, custody providers and their signature schemes sit underneath and migrate on their own schedules, without applications having to change. Each Router declares, per asset, which algorithms that asset's ledger can verify, and never asks for one it cannot. A transaction signature always travels inside a signed FinP2P message, so it is protected in transit even before the ledger moves.</p>
{CLASS_TBL}
<p>The spec is direct about the limit: "An asset on a ledger that still verifies elliptic-curve signatures remains exposed at that ledger until it migrates." FinP2P can protect the conversation between institutions; each chain still has to protect itself. Trust stays with each institution: its own Router, its own keys, its own policy, with settlement coordinated by the Routers, "not by a shared synchronisation service." {OSRC}</p>

<h2 id="tech">Technical detail</h2>
<p>For engineers. Summarised from the spec; read the original before building against it. {OSRC}</p>
<h3 style="margin-top:22px">Signature algorithms</h3>
{ALG_TBL}
<p class="fn">An absent or empty algorithm field must be read as ECDSA secp256k1 over SHA3-256. Hash registry: SHA3-256 by default, plus SHA3-384, SHA3-512, SHA-384 and SHA-512. ML-DSA-65 adds about 3.3 KB per message and ML-DSA-87 about 4.6 KB; Routers must accept at least 16 KB of signature data. Public keys travel in capability lists, and messages carry a 32-byte key ID instead.</p>
<h3 style="margin-top:22px">Connection key exchange</h3>
{GRP_TBL}
<p class="fn">Transport policies: hybrid-or-post-quantum (default), hybrid only, post-quantum only. Classical-only is not an option for a Router that has declared post-quantum transport, and a handshake that falls back to classical with such a peer must be refused. Symmetric protection must be AES-256-GCM or ChaCha20-Poly1305. Server certificates stay classical until public certificate authorities issue post-quantum ones; the spec accepts this because message signatures authenticate the Router independently of TLS. The post-quantum-only groups become mandatory in a later revision, once common TLS libraries and load balancers support them.</p>
<h3 style="margin-top:22px">Identity and signing</h3>
<dl class="terms">
<dt>Key binding</dt><dd>A record tying a post-quantum key to a FinID: algorithm, key, key ID (SHA3-256 of algorithm and key), usage (message, transaction, governance or archive), validity window, status, and three proofs: the FinID's own secp256k1 signature, a signature by the new key, and a Governance Router attestation with a timestamp. Once classical signatures can be forged, a binding with only a classical proof must be rejected.</dd>
<dt>Rotation</dt><dd>A new binding must be signed by the post-quantum key it replaces. Revocation is a status change attested by a Governance Router.</dd>
<dt>FinID version 2</dt><dd>Same 33-byte length as today. Version 1 starts 0x02 or 0x03 followed by the secp256k1 X coordinate; version 2 starts 0x10 followed by the SHA3-256 hash of the algorithm and the first post-quantum key. A version 2 FinID must sign post-quantum only, and advertises a mapping to its ledger accounts, since there is no elliptic-curve key to derive an address from.</dd>
<dt>What gets signed</dt><dd><code>"FinP2P-SIG-v2" || messageType || algorithmSet || hash(envelope, payload)</code>. Binding the ordered algorithm list stops an entry being moved to another set. ML-DSA runs in FIPS 204 pure mode with the context string "FinP2P".</dd>
<dt>Archive attestation</dt><dd>A Merkle tree over a period's receipts, its root signed with an archive-bound key and timestamped, optionally countersigned by a Governance Router or anchored on a ledger. Level 3 Routers must re-attest existing receipts within a governance-set period.</dd>
</dl>

<h2 id="read">Read more</h2>
<p><a class="btn primary" href="{SEC_URL}" target="_blank" rel="noopener">Ownera's specification: Security and Post-Quantum Cryptography ↗</a> <a class="btn" href="/privacy/">Need-to-know privacy on FinP2P</a> <a class="btn" href="/faq/#security">Security FAQ</a></p>
<p class="fn">Standards: {sref(["fips-203","fips-204","fips-205"])}</p>
<div class="note">finp2p.info is independent and is not run, reviewed or endorsed by Ownera. Alon Goren is on the board of Ownera, and Draper Goren Holm, a fund he manages, is an Ownera investor. This page summarises Ownera's public specification; where they differ, Ownera's page wins. Nothing here is investment advice.</div>
</main>'''
write('/security/',chrome('/security/','Post-quantum security on FinP2P','How Ownera\'s proposed FinP2P specification moves the network to post-quantum cryptography: harvest-now-decrypt-later, ML-KEM and ML-DSA, hybrid and post-quantum-only modes, five conformance levels, and what stays with each ledger.',sec_page,extra_head=PCSS,wide=True,og_type='article',
    extra_ld=[{"@type":"TechArticle","@id":SITE+"/security/#article","headline":"Getting FinP2P ready for quantum computers","author":{"@id":SITE+"/#publisher"},"publisher":{"@id":SITE+"/#publisher"},"datePublished":SEC_DATE,"dateModified":TODAY,"mainEntityOfPage":SITE+"/security/","about":["post-quantum cryptography","FinP2P","ML-KEM","ML-DSA","harvest now, decrypt later"],"citation":SEC_URL}]))

# ---------- sources page
SEC_SRC='<h2>Security sources</h2><p>Documents behind the <a href="/security/">post-quantum security page</a>.</p><div class="tbl stack"><table><thead><tr><th>Source</th><th>Publisher · date</th></tr></thead><tbody>'+''.join(f'<tr><td data-th="Source"><a href="{s["url"]}" target="_blank" rel="noopener">{html.escape(s["title"])}</a></td><td data-th="Publisher" style="white-space:nowrap;color:var(--muted);font-size:12.5px">{html.escape(s["pub"])}<br>{s["date"]}</td></tr>' for s in SEC_SOURCES.values())+'</tbody></table></div>'

# ---------- FAQ
SEC_FAQ=[('Security',[
 ('Is FinP2P quantum-safe?',f'Not that we can confirm today. On 3 December 2026 Ownera published a proposed specification revision that sets out how the network moves to post-quantum cryptography, using the NIST standards ML-KEM and ML-DSA. It gives no deployment dates, so we do not describe any of it as live. See <a href="/security/">post-quantum security</a> and <a href="{SEC_URL}" target="_blank" rel="noopener">Ownera\'s specification</a>.'),
 ('What is "harvest now, decrypt later"?','Recording encrypted traffic today and decrypting it once a quantum computer can break the key exchange that protected it. It is why Ownera\'s spec treats post-quantum protection of Router-to-Router connections as the urgent first step: it is the only step that protects data already in flight.'),
 ('Will my institution\'s FinID change?','No. Under the proposed spec an existing FinID stays the same, and post-quantum keys are bound to it with proofs attested by a Governance Router. A new institution can choose a post-quantum-native FinID instead, which has the same length.'),
 ('Do institutions have to upgrade at the same time?','No. The spec defines five cumulative levels that each Router moves through on its own schedule, and a hybrid mode that keeps working with Routers that have not upgraded. Network governance would later set a date after which classical-only connections and messages are refused.'),
 ('Does it protect assets on blockchains?','Only as far as each ledger migrates. FinP2P can protect the messages between institutions, including the transaction signatures inside them, but the ledger still verifies its own signatures. Ownera\'s spec says an asset on a ledger that still verifies elliptic-curve signatures remains exposed at that ledger until it migrates.'),
])]

# ---------- changes, llms
SEC_CHANGES=[{"date":SEC_DATE,"kind":"network","title":"Ownera proposes a post-quantum security specification","body":"Ownera published a proposed FinP2P specification revision for post-quantum cryptography: ML-KEM key exchange on every Router connection, ML-DSA signatures alongside or instead of ECDSA, post-quantum keys bound to existing FinIDs or a new post-quantum-native FinID, re-signing of archived receipts, and five conformance levels. Proposed, with no deployment dates. Explained on a new security page here.","url":SEC_URL,"link":"/security/"}]
SEC_LLMS=f'- {SITE}/security/ : post-quantum security on FinP2P: Ownera\'s PROPOSED spec revision (Dec 2026), threats, hybrid vs post-quantum-only modes, five conformance levels, migration path, ledger limits, algorithm tables\n'
SEC_LLMS_FULL='\n\n# Post-quantum security ('+SITE+'/security/)\n- Status: Ownera published a PROPOSED specification revision on '+SEC_DATE+' ('+SEC_URL+'). No deployment dates. Do not describe FinP2P as quantum-safe in production.\n- Algorithms: ML-KEM (FIPS 203) key exchange over TLS 1.3, X25519MLKEM768 mandatory hybrid group; ML-DSA-65 baseline and ML-DSA-87 high-assurance signatures (FIPS 204); SLH-DSA-SHA2-128s (FIPS 205) reserve for governance and archives.\n- Modes per layer: hybrid (default; DUAL signatures ECDSA then ML-DSA) or post-quantum only (PQC_ONLY; level 3+ only).\n- Levels: 0 classical, 1 PQ transport, 2 agile, 3 PQ signatures and identity, 4 PQ required. Ownera: level 1 is the urgent step.\n- Identity: FinID unchanged, PQ keys bound with three proofs incl. Governance Router attestation; optional FinID v2 (first byte 0x10, SHA3-256 of algorithm and first PQ key).\n- Limit: assets on ledgers that still verify elliptic-curve signatures stay exposed at that ledger until it migrates.\n'
