#!/usr/bin/env python3
"""Build a dependency-free, server-rendered static site for GitHub Pages."""

from __future__ import annotations

import html
import json
import os
import re
import shutil
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).parent
OUT = ROOT / "dist"
SITE_URL = os.environ.get(
    "SITE_URL", "https://pebsteelmanufacturer.github.io/peb-steel-manufacturer"
).rstrip("/")
BASE_PATH = os.environ.get("BASE_PATH", "/peb-steel-manufacturer").strip("/")
PHONE = "+91 94422 77471"
PHONE_LINK = "tel:+919442277471"
WHATSAPP = "https://wa.me/919442277471"
ADDRESS = (
    "First Floor, Dass, Plot No: 110, A1, Thiyagaraja St, next to House Builder, "
    "behind Pondicherry New Stand, Iyyanar Nagar, Raja Nagar, Pudupalaiyam, "
    "Puducherry, 605013, India."
)
GBP = "https://g.page/r/CZVJbV9ruRwnECE/"
REVIEW_URL = "https://g.page/r/CZVJbV9ruRwnECE/review"
MAP_EMBED = (
    "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3903.592045526447"
    "!2d79.81496899999999!3d11.9334536!2m3!1f0!2f0!3f0!3m2!1i1024!2i768"
    "!4f13.1!3m3!1m2!1s0x3a5361007003d9fb%3A0x271cb96b5f6d4995"
    "!2sPEB%20Steel%20Industrial%20Contractor!5e0!3m2!1sen!2sin!4v1798004926450!5m2!1sen!2sin"
)
MAPS_DIRECTIONS = (
    "https://www.google.com/maps/dir/?api=1&destination="
    + quote(ADDRESS, safe="")
)
OFFICE_ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": ADDRESS.removesuffix(", 605013, India."),
    "addressLocality": "Puducherry",
    "addressRegion": "Puducherry",
    "postalCode": "605013",
    "addressCountry": "IN",
}


SERVICES = [
    ("peb-manufacturer", "PEB Manufacturer", "Pre-engineered building design coordination, fabrication and erection for industrial and commercial sites.", "PEB manufacturer, PEB company, PEB fabricator, PEB structure, PEB building, pre-engineered building, prefab building manufacturer"),
    ("industrial-shed-contractor", "Industrial Shed Contractor", "Industrial shed planning, steel fabrication, erection, roofing and project coordination.", "industrial shed contractor, industrial shed builder, industrial shed, steel shed, factory shed, prefabricated shed, shed construction"),
    ("warehouse-construction", "Warehouse Construction", "Warehouse construction planning from site requirements and foundations through steel frame, envelope and handover.", "warehouse construction company, warehouse builder, warehouse construction, PEB warehouse, logistics warehouse, storage shed, turnkey warehouse construction"),
    ("factory-building-contractor", "Factory Building Contractor", "Factory building and factory shed construction coordinated around production flow, access and equipment.", "factory building contractor, factory shed contractor, factory construction, industrial building construction, PEB factory building"),
    ("steel-fabrication-erection", "Steel Fabrication & Erection", "Structural steel detailing coordination, fabrication planning, transport and safe site erection.", "steel structure contractor, steel structure fabricator, structural steel contractor, steel fabrication, steel erection, structural steel fabrication and erection contractor"),
    ("turnkey-industrial-contractor", "Turnkey Industrial Construction", "A coordinated route from project brief through civil work, steel building, roofing and completion.", "turnkey industrial contractor, turnkey industrial warehouse construction company, complete warehouse construction from foundation to roofing, industrial civil contractor"),
    ("industrial-roofing-cladding", "Industrial Roofing & Cladding", "Roof and wall envelope solutions selected for site exposure, thermal needs, drainage and maintenance.", "industrial roofing contractor, roofing shed contractor, roofing shed work, steel roofing sheet and wall cladding contractor, heavy duty industrial shed roofing contractor"),
    ("godown-construction", "Godown & Storage Shed Construction", "Practical godown and storage building construction planned around stock, vehicle access and ventilation.", "godown construction contractor, godown construction, godown shed, godown shed construction cost per sq ft"),
    ("prefab-buildings", "Prefabricated Steel Buildings", "Prefabricated steel building solutions with project-specific engineering and site coordination.", "prefab industrial shed, prefab building manufacturer, metal building, commercial shed, tin shed, sheet shed"),
    ("cold-storage-warehouse", "Cold Storage & PUF Panel Buildings", "Insulated envelope and steel structure coordination for temperature-controlled facilities.", "cold storage warehouse, cold storage PEB building manufacturer, PUF panel warehouse, PUF panel insulated warehouse construction, PUF insulated panels"),
    ("logistics-warehouse", "Logistics Warehouse Construction", "Clear-span and multi-bay warehouse solutions planned for docks, circulation, storage and expansion.", "logistics warehouse, pre-engineered building for logistics warehouse, clear span PEB warehouse construction, high-bay warehouse steel structure manufacturer"),
    ("workshop-mezzanine", "Workshop & Mezzanine Buildings", "Workshop sheds and mezzanine floor layouts coordinated with equipment, access and operational clearances.", "workshop shed, workshop shed construction, mezzanine floor, industrial shed with mezzanine floor construction"),
    ("eot-crane-sheds", "Factory Sheds with EOT Cranes", "Steel building coordination for factory sheds requiring an EOT crane, subject to project-specific engineering.", "factory shed with EOT crane, factory shed construction with EOT crane"),
    ("commercial-steel-buildings", "Commercial & Showroom Steel Buildings", "Steel-framed commercial sheds and showrooms planned for visibility, circulation and future flexibility.", "commercial shed, commercial showroom steel structure building"),
]

INDUSTRIES = [
    ("automotive", "Automotive", "Vehicle and component facilities need orderly material flow, service access, equipment clearances and room for production changes."),
    ("textile", "Textile", "Textile buildings often need practical ventilation, dust management, service access and layouts that support production lines."),
    ("manufacturing", "Manufacturing", "General manufacturing projects are planned around process flow, machine foundations, safe movement and utility routes."),
    ("engineering", "Engineering", "Engineering facilities can require flexible bays, robust floors, lifting equipment and clear working envelopes."),
    ("food-processing", "Food Processing", "Food facilities need a coordinated envelope, cleanable finishes, drainage and a food-safety-led layout."),
    ("pharmaceuticals", "Pharmaceuticals", "Pharmaceutical facilities require specialist process, hygiene, HVAC and regulatory input alongside building coordination."),
    ("logistics", "Logistics", "Logistics buildings benefit from clear circulation, loading interfaces, racking allowances and expansion planning."),
    ("cold-storage", "Cold Storage", "Cold stores require a continuous insulated envelope, thermal-bridge control and refrigeration design by specialists."),
    ("electronics", "Electronics", "Electronics buildings may require controlled environments, dedicated services and coordinated equipment layouts."),
    ("warehousing", "Warehousing", "Warehouses need storage-led clearances, vehicle circulation, docks, floors and future capacity planning."),
    ("fmcg", "FMCG", "FMCG buildings are planned around receiving, storage, packing, dispatch and fast-changing throughput."),
    ("packaging", "Packaging", "Packaging plants need practical line layouts, equipment access, services coordination and maintainable roofing."),
    ("commercial-showrooms", "Commercial Showrooms", "Showrooms balance customer-facing access and visibility with durable, adaptable steel-framed spaces."),
    ("heavy-engineering", "Heavy Engineering", "Heavy engineering projects need early coordination of equipment loads, crane systems, foundations and erection sequence."),
    ("agricultural-storage", "Agricultural Storage", "Agricultural storage needs site-appropriate ventilation, moisture management, handling access and durable cladding."),
    ("distribution-centres", "Distribution Centres", "Distribution centres need safe vehicle circulation, loading bays, high-bay storage coordination and resilient operations."),
    ("automobile-spares", "Automobile Spare Parts", "Parts warehouses need compartmentalized storage, picking flow, inventory protection and practical dispatch access."),
    ("industrial-workshops", "Industrial Workshops", "Workshops need maintainable spans, equipment clearances, ventilation and safe access for materials and people."),
    ("ecommerce-warehousing", "E-commerce Warehousing", "E-commerce facilities need adaptable zones for receiving, picking, packing, returns and dispatch."),
    ("steel-metal-industries", "Steel & Metal Industries", "Steel and metal facilities require careful coordination of handling equipment, heat-generating processes and crane loads."),
]

CITIES = [
    "Pondicherry", "Puducherry", "Chennai", "Coimbatore", "Tiruppur", "Erode",
    "Salem", "Trichy", "Tiruchirappalli", "Madurai", "Hosur", "Vellore",
    "Ranipet", "Ambur", "Krishnagiri", "Dharmapuri", "Namakkal", "Karur",
    "Dindigul", "Thanjavur", "Thoothukudi", "Tirunelveli", "Kanchipuram",
    "Chengalpattu", "Tiruvallur", "Cuddalore", "Villupuram", "Kallakurichi",
    "Ariyalur", "Perambalur", "Sivakasi", "Nagercoil", "Virudhunagar",
    "Ramanathapuram", "Sivaganga", "Pudukkottai", "Tenkasi", "Mayiladuthurai",
    "Tiruvarur", "Tiruvannamalai", "Karaikal",
]

INDUSTRIAL_AREAS = [
    ("ambattur", "Ambattur Industrial Estate", "Chennai"),
    ("guindy", "Guindy Industrial Estate", "Chennai"),
    ("sriperumbudur", "Sriperumbudur Industrial Area", "Chennai"),
    ("oragadam", "Oragadam Industrial Corridor", "Chennai"),
    ("marai-malai-nagar", "Maraimalai Nagar Industrial Area", "Chengalpattu"),
    ("mahindra-world-city", "Mahindra World City", "Chengalpattu"),
    ("irungattukottai", "Irungattukottai Industrial Park", "Chennai"),
    ("pillaipakkam", "Pillaipakkam Industrial Park", "Chennai"),
    ("vallam-vadagal", "Vallam Vadagal Industrial Park", "Chennai"),
    ("gummidipoondi", "Gummidipoondi Industrial Complex", "Tiruvallur"),
    ("thirumudivakkam", "Thirumudivakkam Industrial Estate", "Chennai"),
    ("perungudi", "Perungudi Industrial Zones", "Chennai"),
    ("hosur-sipcot", "Hosur SIPCOT Industrial Complex", "Hosur"),
    ("kurichi-sidco", "Kurichi SIDCO Industrial Estate", "Coimbatore"),
    ("coimbatore-clusters", "Coimbatore Industrial Clusters", "Coimbatore"),
    ("tiruppur-textile", "Tiruppur Textile Industrial Clusters", "Tiruppur"),
    ("erode-industrial", "Erode Industrial Areas", "Erode"),
    ("ranipet-sipcot", "Ranipet SIPCOT Industrial Complex", "Ranipet"),
    ("vellore-industrial", "Vellore Industrial Areas", "Vellore"),
    ("cuddalore-sipcot", "Cuddalore SIPCOT Industrial Complex", "Cuddalore"),
    ("mettu-palayam-puducherry", "Mettupalayam Industrial Estate", "Puducherry"),
    ("thattanchavady", "Thattanchavady Industrial Estate", "Puducherry"),
    ("sedarapet", "Sedarapet Industrial Areas", "Puducherry"),
]

BLOGS = [
    ("what-is-a-peb-building", "What Is a PEB Building?", "A pre-engineered building is a steel building designed for a specific site, use and loading criteria, with components detailed for fabrication and assembled on site."),
    ("how-pre-engineered-buildings-work", "How Does a Pre-Engineered Building Work?", "A PEB project starts with requirements and site data, proceeds through structural design and component fabrication, then transport, erection and building-envelope work."),
    ("peb-warehouse-cost", "How Much Does a PEB Warehouse Cost?", "There is no reliable single price without dimensions, site conditions and scope. A quotation should separate the steel building package from civil, floor, envelope and service costs."),
    ("how-peb-cost-is-calculated", "How Is PEB Construction Cost Calculated?", "PEB construction cost is built from the project brief, design loads, structural scheme, materials, civil works, finishing and delivery scope—not floor area alone."),
    ("steel-rate-per-kg", "What Is the Steel Rate per Kg?", "Steel rates vary with grade, section, market timing, fabrication, coating and delivery. A per-kilogram figure alone is not a comparable turnkey building price."),
    ("peb-vs-rcc-cost", "Is PEB Cheaper Than RCC?", "PEB and RCC costs must be compared for the same usable area, clear height, foundations, floor, envelope and completion scope; neither system is always cheaper."),
    ("industrial-shed-timeline", "How Long Does Industrial Shed Construction Take?", "The programme depends on design approvals, site readiness, foundation and floor work, material procurement, fabrication, weather and erection access."),
    ("best-factory-roofing", "Which Roofing Sheet Is Best for Factories?", "The right roof depends on corrosion exposure, thermal comfort, noise, drainage, daylight, maintenance and whether insulation is required."),
    ("reduce-warehouse-cost", "How to Reduce Warehouse Construction Costs", "Control cost by clarifying the operational brief early, selecting an efficient layout, confirming soil and loads, and avoiding late scope changes."),
    ("build-steel-warehouse", "How to Build a Pre-Engineered Steel Warehouse", "Start with a verified site survey and operational brief, then coordinate engineering, approvals, foundations, fabrication, erection and commissioning."),
    ("select-peb-manufacturer", "How to Select a PEB Manufacturer", "Compare technical scope, design responsibility, material traceability, fabrication quality, erection planning, safety systems and exclusions—not a headline rate alone."),
    ("peb-vs-conventional-steel", "PEB vs Conventional Steel Buildings", "A PEB is a project-engineered steel building approach; conventional steel schemes use different design and fabrication workflows. Compare the complete engineered solution."),
    ("warehouse-land-requirements", "How Much Land Is Required for a Warehouse?", "Land area depends on building footprint plus setbacks, access roads, truck turning, parking, fire access, drainage, utilities and future expansion."),
    ("solar-panels-on-peb", "Can PEB Buildings Support Solar Panels?", "Solar panels can be considered only after a qualified engineer checks the roof structure, support details, wind actions, maintenance access and local loads."),
    ("factory-shed-eot-crane", "How to Plan a Factory Shed with an EOT Crane", "Crane capacity, wheel loads, runway beams, column spacing, clearances and foundation loads must be established before the building frame is designed."),
    ("what-is-mezzanine-floor", "What Is a Mezzanine Floor?", "A mezzanine is an intermediate floor within a building volume. Its use, occupancy, loading, access, fire planning and supporting structure need coordinated design."),
    ("clear-span-warehouse", "What Is a Clear-Span Warehouse?", "A clear-span warehouse provides a large unobstructed internal width, subject to engineering, site constraints, intended use and cost trade-offs."),
    ("what-are-puf-panels", "What Are PUF Insulated Panels?", "PUF panels are factory-made insulated sandwich panels with a polyurethane foam core; panel specification and installation details affect thermal performance."),
    ("plan-cold-storage", "How to Plan a Cold Storage Warehouse", "Plan temperature zones, product flow, insulation, vapour control, refrigeration, floors, doors and backup operations as one coordinated system."),
    ("cyclone-resistant-shed", "How to Design a Cyclone-Resistant Industrial Shed", "Wind design must use applicable codes, verified site parameters and a qualified structural engineer; connections, cladding and foundations all matter."),
    ("what-is-is-800", "What Is IS 800?", "IS 800 is India's code of practice for general construction in steel. The project engineer must identify the applicable edition and design basis."),
    ("turbo-ventilators-skylights", "What Are Turbo Ventilators and Skylights?", "Turbo ventilators assist roof-level air extraction and skylights admit daylight; both require climate, layout, safety and maintenance planning."),
    ("steel-shed-foundation", "What Foundation Is Required for a Steel Shed?", "Foundation selection depends on geotechnical investigation, column reactions, groundwater, drainage, floor loads and site conditions."),
    ("peb-building-lifespan", "What Is the Lifespan of a PEB Building?", "Service life depends on design, exposure, coating, detailing, workmanship, maintenance and operational changes; no single lifespan fits every site."),
    ("steel-fabrication-erection", "What Is Steel Fabrication and Erection?", "Fabrication converts approved design information into steel components; erection assembles and secures them on site under a planned safety and quality process."),
    ("protect-steel-corrosion", "How to Protect Steel from Corrosion", "Corrosion protection begins with exposure assessment, compatible coating systems, good detailing, proper application and scheduled inspection."),
    ("coastal-industrial-building", "How to Plan a Coastal Industrial Building", "Coastal projects need attention to wind exposure, salt-laden air, drainage, corrosion protection, envelope detailing and construction logistics."),
    ("puf-panels-vs-metal-sheets", "PUF Panels vs Metal Sheets", "Insulated PUF panels and single-skin metal sheets serve different thermal, operational and budget needs; compare full envelope performance and maintenance."),
    ("peb-quotation-information", "What Information Is Needed for a PEB Quotation?", "A useful quotation brief includes location, dimensions, use, loads, soil data, envelope, floors, crane or mezzanine needs, scope boundaries and target dates."),
]

COST_GUIDES = [
    ("peb-construction-cost", "PEB Construction Cost Guide", "A practical guide to PEB construction cost per sq ft, PEB rate per kg, inclusions, exclusions and the information needed for a comparable quotation."),
    ("industrial-shed-cost", "Industrial Shed & Warehouse Construction Cost", "Understand industrial shed construction cost per sq ft, warehouse construction cost per sq ft, turnkey rates and the factors that change the scope."),
    ("factory-godown-roofing-cost", "Factory, Godown & Roofing Cost Guide", "Compare factory shed fabrication and erection cost per sq ft, godown shed construction cost per sq ft and industrial roofing shed work rate per sq ft without assuming a fixed rate."),
]

FAQS = [
    ("What information is needed for a quotation?", "Share the project location, proposed use, length, width, eave height, clear span, site or soil information, required scope and expected start date. Crane, mezzanine, insulation, solar and ventilation needs should be noted."),
    ("Do you provide turnkey construction?", "Turnkey scope can be discussed project by project. The quotation should clearly list design responsibilities, civil work, steel supply, fabrication, erection, roofing, cladding, flooring, taxes and exclusions."),
    ("Can you visit our site?", "Request a site visit with the location and project contact details. Availability and travel are confirmed directly before a visit is scheduled."),
    ("Do you have published standard prices?", "No approved rates were supplied for this website. The calculator therefore does not invent a price; submit project details for a customised quotation."),
    ("Are the listed cities branch offices?", "No. The Puducherry address shown is the business office. Other cities and industrial areas are service locations only; no branch offices are claimed."),
    ("Do you publish completed projects or reviews?", "No project records, customer testimonials or review excerpts were supplied. Use the linked Google profile to read current reviews; project details can be added after business verification."),
    ("Who approves structural design?", "Project-specific structural design, loads, foundations, code compliance and safety provisions must be reviewed and approved by qualified professionals for the actual site and use."),
    ("Can a steel building carry solar panels or an EOT crane?", "These requirements must be included in the original design brief and assessed by a qualified engineer. Do not add loads to an existing building without a structural assessment."),
]

KEYWORD_GROUPS = {
    "services/peb-manufacturer": [
        "PEB contractor", "PEB company", "PEB manufacturer", "PEB fabricator",
        "prefab building manufacturer", "PEB structure", "PEB building",
        "pre-engineered building", "prefabricated shed", "metal building",
        "Best PEB manufacturer for industrial warehouse",
        "Turnkey PEB building design fabrication and erection",
        "Pre-engineered steel building contractor for factories",
        "How to build a pre-engineered steel warehouse",
    ],
    "services/industrial-shed-contractor": [
        "industrial shed contractor", "industrial shed builder", "industrial shed",
        "steel shed", "factory shed", "storage shed", "sheet shed", "tin shed",
        "commercial shed", "workshop shed", "prefab industrial shed",
        "shed construction", "shed fabrication",
        "Industrial shed construction with civil work and flooring",
        "Multi-bay industrial factory shed construction",
    ],
    "services/warehouse-construction": [
        "warehouse construction company", "warehouse builder", "warehouse construction",
        "PEB warehouse", "logistics warehouse", "clear span PEB warehouse construction",
        "pre-engineered building for logistics warehouse",
        "high-bay warehouse steel structure manufacturer",
        "Complete warehouse construction from foundation to roofing",
        "Turnkey industrial warehouse construction company",
    ],
    "services/factory-building-contractor": [
        "factory building contractor", "factory shed contractor", "factory construction",
        "industrial building construction", "PEB factory building",
        "Factory shed construction with EOT crane",
        "factory shed with EOT crane",
    ],
    "services/steel-fabrication-erection": [
        "steel structure contractor", "steel structure fabricator",
        "structural steel contractor", "steel fabrication", "steel erection",
        "structural steel fabrication and erection contractor",
        "IS 800 compliant structural steel fabricator",
    ],
    "services/turnkey-industrial-contractor": [
        "turnkey industrial contractor", "industrial civil contractor",
        "turnkey warehouse construction",
    ],
    "services/industrial-roofing-cladding": [
        "industrial roofing contractor", "roofing shed contractor", "roofing shed work",
        "steel roofing sheet and wall cladding contractor",
        "heavy duty industrial shed roofing contractor",
        "industrial roofing shed work rate per sq ft",
        "Which roofing sheet is best for factories?",
        "What are turbo ventilators and skylights?",
    ],
    "services/godown-construction": [
        "godown construction contractor", "godown construction", "godown shed",
        "godown shed construction cost per sq ft", "end-to-end godown construction contractor",
        "agricultural storage",
    ],
    "services/prefab-buildings": [
        "prefab building manufacturer", "prefab industrial shed", "metal building",
        "commercial shed", "tin shed", "sheet shed", "prefabricated shed",
        "prefab industrial shed with turbo ventilators and skylights",
    ],
    "services/cold-storage-warehouse": [
        "cold storage warehouse", "cold storage PEB building manufacturer",
        "PUF panel warehouse", "PUF panel insulated warehouse construction",
        "PUF insulated panels", "What are PUF insulated panels?",
        "How to plan a cold storage warehouse",
    ],
    "services/logistics-warehouse": [
        "logistics warehouse", "clear span PEB warehouse construction",
        "pre-engineered building for logistics warehouse",
    ],
    "services/workshop-mezzanine": [
        "workshop shed construction", "mezzanine floor",
        "industrial shed with mezzanine floor construction",
        "What is a mezzanine floor?", "What is a clear span warehouse?",
    ],
    "services/eot-crane-sheds": [
        "factory shed with EOT crane", "factory shed construction with EOT crane",
        "How to plan a factory shed with an EOT crane?",
    ],
    "services/commercial-steel-buildings": [
        "commercial showroom steel structure building",
    ],
    "cost-guides/peb-construction-cost": [
        "PEB construction cost per sq ft", "PEB rate per kg",
        "Pre-engineered building steel rate per kg",
    ],
    "cost-guides/industrial-shed-cost": [
        "Industrial shed construction cost per sq ft", "Warehouse construction cost per sq ft",
        "Shed construction cost", "PEB warehouse construction cost per sq ft",
        "Industrial shed construction cost per square foot",
        "Turnkey warehouse construction rate per sq ft",
        "PEB structure vs RCC building construction cost",
    ],
    "cost-guides/factory-godown-roofing-cost": [
        "Factory shed fabrication and erection cost per sq ft",
        "Godown shed construction cost per sq ft",
        "Industrial roofing shed work rate per sq ft",
    ],
    "blog/peb-vs-rcc-cost": [
        "PEB vs RCC cost", "PEB warehouse vs conventional concrete building",
        "PEB structure vs RCC building construction cost",
    ],
    "blog/cyclone-resistant-shed": [
        "Cyclone resistant PEB steel structure design",
        "How to design a cyclone-resistant industrial shed?",
    ],
    "blog/solar-panels-on-peb": [
        "Warehouse construction contractor for solar panel roof load",
        "Can PEB buildings support solar panels?",
    ],
    "blog/steel-rate-per-kg": ["What is the steel rate per kg?"],
    "blog/industrial-shed-timeline": ["How long does industrial shed construction take?"],
    "blog/reduce-warehouse-cost": ["How to reduce warehouse construction costs?"],
    "blog/warehouse-land-requirements": ["How much land is required for a warehouse?"],
    "blog/peb-building-lifespan": ["What is the lifespan of a PEB building?"],
    "blog/steel-fabrication-erection": ["What is steel fabrication and erection?"],
    "blog/protect-steel-corrosion": ["How to protect steel from corrosion?"],
    "blog/coastal-industrial-building": ["How to plan a coastal industrial building?"],
    "blog/steel-shed-foundation": ["What foundation is required for a steel shed?"],
    "blog/peb-quotation-information": ["What information is needed for a PEB quotation?"],
}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def route(path: str) -> str:
    path = path.strip("/")
    prefix = f"/{BASE_PATH}" if BASE_PATH else ""
    return f"{prefix}/{path}/" if path else f"{prefix}/"


def asset_url(path: str) -> str:
    prefix = f"/{BASE_PATH}" if BASE_PATH else ""
    return f"{prefix}/{path.lstrip('/')}"


def url(path: str) -> str:
    return f"{SITE_URL}/{path.strip('/')}" + ("/" if path.strip("/") else "")


def slug(text: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


def city_route_slug(city: str) -> str:
    aliases = {"pondicherry": "puducherry", "trichy": "tiruchirappalli"}
    city_slug = slug(city)
    return aliases.get(city_slug, city_slug)


def link(path: str, label: str, css: str = "") -> str:
    return f'<a class="{esc(css)}" href="{esc(route(path))}">{esc(label)}</a>'


def schema_script(items: list[dict]) -> str:
    encoded = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    encoded = encoded.replace("</", "<\\/")
    return f'<script type="application/ld+json">{encoded}</script>'


def breadcrumbs(path: str, title: str) -> tuple[str, dict]:
    parts = [part for part in path.split("/") if part]
    visible = ['<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>']
    elements = [{
        "@type": "ListItem",
        "position": 1,
        "name": "Home",
        "item": url(""),
    }]
    parent = ""
    for index, part in enumerate(parts):
        parent = f"{parent}/{part}".strip("/")
        name = title if index == len(parts) - 1 else part.replace("-", " ").title()
        if index < len(parts) - 1:
            visible.append(f'<li>{link(parent, name)}</li>')
            item_url = url(parent)
        else:
            visible.append(f'<li aria-current="page">{esc(name)}</li>')
            item_url = url(parent)
        elements.append({
            "@type": "ListItem",
            "position": index + 2,
            "name": name,
            "item": item_url,
        })
    visible.append("</ol></nav>")
    return "".join(visible), {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": elements,
    }


def office_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "GeneralContractor"],
        "name": "PEB Steel Industrial Contractor",
        "url": url(""),
        "telephone": PHONE,
        "address": OFFICE_ADDRESS,
        "hasMap": GBP,
        "sameAs": [GBP],
        "areaServed": [
            {"@type": "AdministrativeArea", "name": "Puducherry"},
            {"@type": "AdministrativeArea", "name": "Tamil Nadu"},
        ],
    }


def faqs_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in items
        ],
    }


def header() -> str:
    nav = [
        ("", "Home"), ("about", "About"), ("services", "Services"),
        ("industries", "Industries"), ("locations", "Locations"),
        ("projects", "Projects"), ("blog", "Insights"),
    ]
    return f"""
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header">
      <div class="container header-inner">
        <a class="brand" href="{esc(route(''))}" aria-label="PEB Steel Industrial Contractor home">
          <span class="brand-mark" aria-hidden="true">PEB</span>
          <span class="brand-copy"><strong>PEB Steel</strong><small>Industrial Contractor</small></span>
        </a>
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav">Menu</button>
        <nav id="primary-nav" class="primary-nav" aria-label="Primary navigation">
          {''.join(link(path, label) for path, label in nav)}
          {link('request-quote', 'Get a Quote', 'nav-cta')}
        </nav>
      </div>
    </header>"""


def footer() -> str:
    service_links = "".join(
        link(f"services/{item[0]}", item[1]) for item in SERVICES[:6]
    )
    location_links = "".join(
        link(f"locations/{slug(city)}", city)
        for city in ["Puducherry", "Chennai", "Coimbatore", "Hosur", "Madurai", "Karaikal"]
    )
    industry_links = "".join(
        link(f"industries/{item[0]}", item[1])
        for item in INDUSTRIES[:6]
    )
    return f"""
    <footer class="site-footer">
      <div class="container footer-grid">
        <div><a class="footer-brand" href="{esc(route(''))}">PEB Steel Industrial Contractor</a>
          <p>Industrial steel building, fabrication and construction enquiries.</p>
          <p><strong>Office:</strong> {esc(ADDRESS)}</p>
          <p><a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a></p>
          <p><a href="{esc(GBP)}" target="_blank" rel="noopener">Google Business Profile &amp; directions</a></p>
          <p><a href="{esc(REVIEW_URL)}" target="_blank" rel="noopener">View or write a Google review</a></p>
        </div>
        <div><h2>Services</h2>{service_links}{link("services", "All services")}</div>
        <div><h2>Locations</h2>{location_links}{link("locations", "All service locations")}</div>
        <div><h2>Explore</h2>{industry_links}{link("industries", "All industries")}{link("projects", "Projects")}{link("projects/ongoing", "Ongoing projects")}{link("projects/completed", "Completed projects")}{link("case-studies", "Case studies")}{link("blog", "Blog and guides")}{link("customer-reviews", "Customer reviews")}{link("cost-guides", "Cost guides")}{link("cost-calculator", "PEB cost calculator")}{link("faqs", "FAQs")}{link("contact", "Contact")}{link("privacy-policy", "Privacy policy")}{link("terms-and-conditions", "Terms")}</div>
      </div>
      <div class="container footer-bottom"><span>© {__import__('datetime').date.today().year} PEB Steel Industrial Contractor</span><span>Service-area pages do not imply local branches.</span></div>
    </footer>
    <div class="mobile-actions" aria-label="Quick contact">
      <a href="{esc(PHONE_LINK)}">Call Now</a>
      <a href="{esc(WHATSAPP)}" target="_blank" rel="noopener">WhatsApp</a>
      {link("request-quote", "Get Quote")}
    </div>"""


def contact_form(title: str = "Tell us about your project") -> str:
    return f"""
    <section class="section quote-section" id="enquiry">
      <div class="container quote-grid">
        <div><p class="eyebrow">Project enquiry</p><h2>{esc(title)}</h2>
          <p>Required: name, phone, project location and service. Your browser prepares a message to WhatsApp; it is delivered only after you review and send it there.</p>
          <p><a class="text-link" href="{esc(PHONE_LINK)}">Call {esc(PHONE)}</a> · <a class="text-link" href="{esc(WHATSAPP)}" target="_blank" rel="noopener">Open WhatsApp</a></p>
        </div>
        <form class="lead-form" data-lead-form>
          <div class="form-grid">
            <label>Name <input name="name" autocomplete="name" required maxlength="100"></label>
            <label>Phone <input name="phone" type="tel" autocomplete="tel" required maxlength="30"></label>
            <label>Email <input name="email" type="email" autocomplete="email" maxlength="150"></label>
            <label>Company <input name="company" autocomplete="organization" maxlength="120"></label>
            <label>Project location <input name="location" autocomplete="address-level2" required maxlength="120"></label>
            <label>Required service <select name="service" required>
              <option value="">Select a service</option>
              {''.join(f'<option>{esc(item[1])}</option>' for item in SERVICES)}
              <option>Request a site visit</option>
            </select></label>
            <label>Industry <input name="industry" maxlength="100"></label>
            <label>Plot size / building area <input name="area" maxlength="100" placeholder="If known"></label>
            <label class="form-wide">Requirements <textarea name="requirements" rows="4" maxlength="1200" placeholder="Dimensions, clear span, crane, mezzanine, insulation, flooring, solar, or other needs"></textarea></label>
            <label>Expected starting date <input name="start_date" type="date"></label>
          </div>
          <label class="honeypot" aria-hidden="true">Leave this field empty <input name="website" tabindex="-1" autocomplete="off"></label>
          <label class="consent"><input name="consent" type="checkbox" required> I agree to share these details with PEB Steel Industrial Contractor to respond to this enquiry.</label>
          <button class="button button-primary" type="submit">Continue to WhatsApp</button>
          <p class="form-status" role="status" aria-live="polite"></p>
          <p class="form-note">No enquiry is stored or submitted by this website. Your message opens in WhatsApp for you to review and send.</p>
        </form>
      </div>
    </section>"""


def map_section(label: str = "Puducherry office") -> str:
    return f"""
    <section class="section map-section">
      <div class="container map-grid">
        <div><p class="eyebrow">Visit or call</p><h2>{esc(label)}</h2>
          <address>{esc(ADDRESS)}</address>
          <p><a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a></p>
          <div class="button-row"><a class="button button-secondary" href="{esc(GBP)}" target="_blank" rel="noopener">Google Business Profile</a>
          <a class="text-link" href="{esc(MAPS_DIRECTIONS)}" target="_blank" rel="noopener">Get directions</a></div>
        </div>
        <iframe title="Map showing the actual Puducherry office of PEB Steel Industrial Contractor" src="{esc(MAP_EMBED)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
    </section>"""


def cta(title: str, text: str = "Share your location, building use and approximate dimensions for a project discussion.") -> str:
    return f"""
    <section class="cta-band"><div class="container cta-inner"><div><h2>{esc(title)}</h2><p>{esc(text)}</p></div>
      <div class="button-row"><a class="button button-light" href="{esc(route('request-quote'))}">Get Free Quote</a>
      <a class="button button-outline-light" href="{esc(PHONE_LINK)}">Call Now</a>
      <a class="button button-outline-light" href="{esc(WHATSAPP)}" target="_blank" rel="noopener">WhatsApp Enquiry</a></div>
    </div></section>"""


def faq_html(items: list[tuple[str, str]]) -> str:
    return '<section class="section"><div class="container narrow"><p class="eyebrow">Common questions</p><h2>Frequently asked questions</h2><div class="faq-list">' + "".join(
        f'<details><summary>{esc(question)}</summary><p>{esc(answer)}</p></details>'
        for question, answer in items
    ) + "</div></div></section>"


def tiles(items: list[tuple[str, str, str]], root: str) -> str:
    return '<div class="card-grid">' + "".join(
        f'<article class="card"><h3>{link(f"{root}/{item[0]}", item[1])}</h3><p>{esc(item[2])}</p><a class="text-link" href="{esc(route(f"{root}/{item[0]}"))}">Explore {esc(item[1])} →</a></article>'
        for item in items
    ) + "</div>"


def section(title: str, paragraphs: list[str], eyebrow: str = "") -> str:
    return (
        '<section class="section"><div class="container narrow">'
        + (f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else "")
        + f"<h2>{esc(title)}</h2>"
        + "".join(f"<p>{esc(p)}</p>" for p in paragraphs)
        + "</div></section>"
    )


def page_content(kind: str, data: dict, path: str) -> tuple[str, list[tuple[str, str]], list[dict]]:
    faqs: list[tuple[str, str]] = []
    extra_schema: list[dict] = []
    title = data["title"]
    if kind == "home":
        content = f"""
        <section class="hero"><div class="container hero-grid">
          <div class="hero-copy"><p class="eyebrow">Industrial steel buildings · Puducherry &amp; Tamil Nadu</p>
            <h1>PEB Manufacturer &amp; Industrial Steel Building Contractor</h1>
            <p class="hero-lede">PEB manufacturing coordination, industrial sheds, warehouse construction, factory buildings, steel fabrication and turnkey construction for project-specific requirements.</p>
            <div class="button-row"><a class="button button-primary" href="{esc(route('request-quote'))}">Get Free Quote</a><a class="button button-secondary" href="{esc(PHONE_LINK)}">Call Now</a><a class="button button-whatsapp" href="{esc(WHATSAPP)}" target="_blank" rel="noopener">WhatsApp Enquiry</a></div>
            <a class="text-link hero-explore" href="{esc(route('services'))}">Explore Services ↓</a>
          </div>
          <div class="hero-image"><img src="{esc(asset_url('assets/industrial-building.svg'))}" alt="Illustrative industrial steel building frame; not a PEB Steel completed project" fetchpriority="high"><span>Illustrative building image · not a company project</span></div>
        </div></section>
        <section class="section"><div class="container"><p class="eyebrow">Building solutions</p><h2>Steel building services, coordinated around your brief</h2>
          <p class="section-intro">From an industrial shed to a logistics warehouse, define the operational need first. Scope, engineering, foundations, steelwork and envelope are then coordinated for the site.</p>
          {tiles(SERVICES[:8], 'services')}
        </div></section>
        {section("PEB manufacturing and industrial construction", [
            "A pre-engineered building is not a fixed kit or a substitute for project-specific engineering. Span, height, wind exposure, use, equipment and local site conditions determine the structural and envelope design.",
            "PEB Steel Industrial Contractor supports enquiries for PEB structures, industrial sheds, warehouses, factory buildings, godowns, workshops, steel fabrication and erection, roofing and cladding, and turnkey industrial construction. Civil work, floors, cranes, insulation and other items must be confirmed in the written scope.",
            "For a useful first discussion, share location, length, width, eave height, intended use, soil information, clear-span needs, EOT crane or mezzanine requirements, and target start date."
        ], "About the work")}
        <section class="section section-muted"><div class="container"><p class="eyebrow">Industries</p><h2>Buildings for industrial operations</h2>{tiles(INDUSTRIES[:8], 'industries')}</div></section>
        {section("How a project moves forward", [
            "1. Brief and site information: confirm use, dimensions, access, soil data, loads, utilities and approvals.",
            "2. Scope and engineering: identify design responsibilities, structural criteria, foundation interfaces, envelope and exclusions with qualified professionals.",
            "3. Fabrication and site readiness: coordinate approved drawings, materials, quality checks, foundations, transport and erection planning.",
            "4. Erection and close-out: assemble steel safely, complete agreed roofing and cladding, inspect work and document handover."
        ])}
        <section class="section"><div class="container"><p class="eyebrow">Where we work</p><h2>Service locations</h2><p class="section-intro">The business address is in Puducherry. Listed cities are service areas, not branch offices; site feasibility and travel are confirmed for each enquiry.</p>                {tiles([(city_route_slug(c), "Puducherry" if city_route_slug(c) == "puducherry" else ("Tiruchirappalli" if city_route_slug(c) == "tiruchirappalli" else c), f"PEB, shed and warehouse construction enquiries for projects in {c}; project scope and site feasibility confirmed individually.") for c in CITIES[:12] if city_route_slug(c) == slug(c)], 'locations')}<p>{link('locations', 'View all service locations →', 'text-link')}</p></div></section>
        <section class="section section-muted"><div class="container"><p class="eyebrow">Plan a budget</p><h2>Estimate the building area, then request a quotation</h2><p>Use the calculator to organise dimensions and requirements. No approved price rates are configured, so it will not invent a cost estimate.</p>{link('cost-calculator', 'Open the PEB cost calculator →', 'button button-primary')}</div></section>
        <section class="section"><div class="container narrow"><p class="eyebrow">Projects and reviews</p><h2>Only verified project details belong here</h2><p>No project records, completed-work photos, customer testimonials or review excerpts were provided for publication. We do not present stock images as completed work. Read current customer feedback on the linked Google profile.</p><div class="button-row">{link('projects', 'Project information', 'button button-secondary')}<a class="button button-primary" href="{esc(REVIEW_URL)}" target="_blank" rel="noopener">View or Write a Google Review</a></div></div></section>
        <section class="section section-muted"><div class="container"><p class="eyebrow">Latest guidance</p><h2>Answers for industrial building decisions</h2>{tiles([("peb-vs-rcc-cost", "PEB vs RCC cost", "Compare equivalent scope before comparing building systems."), ("select-peb-manufacturer", "Selecting a PEB manufacturer", "Review engineering scope, quality, erection and exclusions."), ("peb-quotation-information", "PEB quotation checklist", "Prepare the project details needed for a useful estimate.")], 'blog')}</div></section>
        {faq_html(FAQS[:5])}
        {map_section("Our actual office in Puducherry")}
        {contact_form("Planning an industrial building?")}
        """
        faqs = FAQS[:5]
    elif kind == "service":
        name, service_title, description, keywords = data["item"]
        details = {
            "peb-manufacturer": ["PEB building design, fabrication and erection are planned from approved project information, not a standard steel quantity. A pre-engineered steel building contractor for factories must coordinate use, span, height, loading, site exposure and interface details.", "Typical applications include PEB warehouses, factory buildings, logistics facilities, workshops and industrial sheds. Clear-span and multi-bay layouts, high-bay space, skylights, turbo ventilators, insulated panels, mezzanines and EOT crane provisions can be assessed where the brief requires them.", "The construction sequence usually covers a verified site brief, engineering and approvals, foundation coordination, shop detailing, material procurement, fabrication, inspection, transport, erection, roofing, cladding and close-out. Qualified professionals must approve structural design and code compliance."],
            "industrial-shed-contractor": ["Industrial shed construction combines a structural frame with appropriate foundations, roofing, wall cladding, drainage and operational access. The contractor scope may range from steel supply and erection to industrial shed construction with civil work and flooring; inclusions must be stated in the quotation.", "Shed types include factory sheds, storage sheds, sheet or metal sheds, commercial sheds, workshop sheds and prefabricated sheds. Building use determines clear span, bay spacing, eave height, ventilation, daylight and whether a mezzanine or crane is practical.", "Before fabrication, confirm soil conditions, wind exposure, machine or crane loads, access, floor duty, drainage and future expansion. Steel erection needs an approved method statement, lifting plan, trained crews and appropriate inspection."],
            "warehouse-construction": ["A warehouse construction company should plan the entire operating envelope: footprint, clear height, racking, vehicle paths, loading bays, fire access, floor performance and utilities. Complete warehouse construction from foundation to roofing needs clearly agreed scope and design interfaces.", "Solutions may include clear-span PEB warehouse construction, multi-bay or high-bay warehouse frames, logistics warehouses, godowns, cold storage and PUF panel warehouses. A pre-engineered building for a logistics warehouse needs early coordination of docks, circulation, storage equipment and future growth.", "The foundation depends on geotechnical data and column reactions. Flooring, roof drainage, insulation, solar loading, skylights and wall cladding affect both budget and programme; a qualified engineer must verify all structural requirements."],
            "factory-building-contractor": ["Factory building construction begins with the production process. Identify machinery, movement, crane requirements, utilities, floor needs, fire strategy, ventilation, material receiving and future expansion before fixing a steel frame.", "Factory shed contractors can coordinate multi-bay PEB factory buildings, industrial sheds, workshops and heavy engineering space. A factory shed with EOT crane requires crane loads, runway beams, clearances and foundation reactions to be integrated into engineered design.", "Foundation and floor design rely on site investigation, column loads, equipment information and intended floor use. Fabrication follows approved drawings; erection and roofing are scheduled around access, weather, safety and operational interfaces."],
            "steel-fabrication-erection": ["Structural steel fabrication and erection converts an approved design into inspected steel components and a safely assembled frame. Scope should identify detailing responsibility, material grade and traceability, welding and bolting requirements, coating, transport and site tolerances.", "Steel structure fabricators support PEB frames, industrial sheds, warehouses, crane-supporting frames and commercial steel buildings. An IS 800 compliant structural steel fabricator must work to the project design basis and applicable requirements; compliance must be established by qualified project professionals, not assumed from marketing text.", "Quality planning covers approved drawings, incoming material checks, fabrication inspections, traceable records, coating checks, safe lifting, temporary stability and final alignment. Erection sequencing is specific to the site and engineered structure."],
            "turnkey-industrial-contractor": ["A turnkey industrial contractor coordinates agreed parts of industrial building delivery under a clear scope matrix. Confirm who owns design, approvals, civil works, floors, steel, roofing, cladding, drainage, utilities, safety and taxes before comparing offers.", "Turnkey PEB building design, fabrication and erection can be coordinated with civil work, floor construction and envelope installation. The complete package can cover a warehouse, factory, godown or industrial shed, but specialist systems remain subject to separate design and approval where applicable.", "Programme and cost depend on the site, approvals, soil, supply chain, construction access, weather, materials and changes to the brief. Written milestones, exclusions, inspection points and handover records help reduce uncertainty."],
            "industrial-roofing-cladding": ["Industrial roofing and wall cladding protect the building and influence daylight, heat gain, water management, corrosion durability and maintenance. Select a steel roofing sheet or insulated panel after reviewing exposure, occupancy, thermal needs and local conditions.", "Scope can include roof sheets, wall cladding, flashings, gutters, ridge details, fasteners, insulation, skylights and turbo ventilators. Coastal and corrosive sites need a suitable coating and detailing strategy selected for actual exposure.", "Installation quality depends on support spacing, fasteners, laps, penetrations, drainage falls, safe access and weather protection. Solar panels should only be added after structural review of the roof and support connections."],
            "godown-construction": ["Godown construction should protect stored goods while enabling safe receiving, stacking, handling and dispatch. A godown construction contractor needs the location, commodity, storage method, handling equipment, floor requirements and vehicle access to define scope.", "A godown shed may be designed as a steel or PEB structure, with suitable height, ventilation, cladding, drainage and lighting. Agricultural storage, industrial stock and distribution uses have different moisture, fire and access needs.", "Site investigation informs foundations; floor design follows storage and equipment loads. Project cost and programme depend on dimensions, steel design, floor and civil scope, roof and wall materials, transport and erection."],
            "prefab-buildings": ["Prefabricated steel buildings use components prepared off site and assembled at the project location. Prefabrication can support predictable installation when design, approvals, logistics and site readiness are coordinated.", "Applications include prefab industrial sheds, metal buildings, sheet sheds, commercial sheds, workshops and storage buildings. Whether the right solution uses a clear span, multiple bays, insulated panels or conventional cladding depends on actual project needs.", "Design considers wind and other applicable actions, use, span, height, foundations, drainage and connections. Fabrication, erection, roofing and cladding follow approved documents and quality checks."],
            "cold-storage-warehouse": ["Cold storage PEB buildings coordinate the steel frame with an insulated envelope and specialist refrigeration systems. Temperature zones, product type, door cycles and process flow influence layout and panel selection.", "PUF panel insulated warehouse construction requires attention to continuity, vapour control, thermal bridges, joints, floor insulation and cold-room interfaces. Refrigeration, fire, electrical and food-safety designs require their respective qualified specialists.", "Foundation and floor details depend on soil, storage loads, temperature conditions and equipment. A cold storage PEB building manufacturer or contractor should define responsibilities for panels, refrigeration interfaces, roof loading and commissioning before pricing."],
            "logistics-warehouse": ["Logistics warehouse design organizes receiving, storage, picking, dispatch and vehicle circulation. Clear height, clear span, dock positions, racking and high-bay storage are established from the operating brief.", "A clear-span PEB warehouse or multi-bay steel building can support logistics operations when engineered for the site and intended loads. Plan loading bays, yard, drainage, fire access, lighting, ventilation, solar readiness and expansion routes together.", "The overall scope may include foundations, floor, steel, roofing, cladding, dock interfaces and site works. Costs depend on the complete brief; final structural systems and quantities require project-specific design."],
            "workshop-mezzanine": ["Workshop buildings and mezzanine floors are planned around equipment, work cells, access, storage and safe movement. A mezzanine changes structural loading, egress and building services, so it should be included at concept stage.", "Workshop shed construction can include steel framing, roofing, wall cladding, ventilation, daylight and equipment openings. Mezzanine use, occupancy, floor loading, stairs, guarding and fire planning need coordinated review.", "Foundation design follows verified soil and frame reactions. Fabrication, erection and envelope installation must preserve equipment clearances and allow future maintenance."],
            "eot-crane-sheds": ["Factory shed construction with an EOT crane starts by defining crane capacity, duty, wheel loads, span, runway geometry, operating clearances and frequency. These inputs affect columns, runway beams, bracing and foundations.", "Crane runway structures and building frames require integrated engineering. Do not retrofit an EOT crane or change crane duty without a qualified structural assessment and documented approval.", "The construction process coordinates civil foundations, crane-supporting steel, erection sequence, survey checks, rail alignment and specialist testing. Costs vary with the crane brief, frame, foundations and agreed supply scope."],
            "commercial-steel-buildings": ["Commercial showroom steel structures combine a flexible steel frame with access, customer circulation, visibility and building-envelope requirements. The design brief should distinguish public and service areas.", "A commercial shed or showroom can use insulated or single-skin cladding, daylight, partitions and a mezzanine where suitable. Signage, fire strategy, accessibility and local approvals should be addressed by the relevant project professionals.", "Foundations depend on the site and structural reactions. Roofing, wall cladding, drainage, façade finishes and services establish scope, timeline and cost."],
        }
        paragraphs = details.get(name, details["peb-manufacturer"])
        faqs = [
            (f"What does {service_title.lower()} include?", f"Scope is agreed for each project and may include design coordination, steel supply, fabrication, erection, roofing, cladding and civil work. The quotation identifies inclusions and exclusions."),
            ("What affects project cost and timeline?", "Building dimensions, loads, soil, foundations, floor, envelope, transport, approvals, weather, site readiness and agreed scope all affect cost and programme."),
            ("Can you quote a project in my city?", "Share the site location and project brief. Listed locations are service areas, not local branch offices; feasibility and travel are confirmed for each enquiry."),
        ]
        content = f"""
        <section class="section"><div class="container narrow"><p class="eyebrow">Service overview</p><p class="answer-first">{esc(description)}</p>
        {''.join(f'<p>{esc(p)}</p>' for p in paragraphs)}
        <h2>Benefits and suitable applications</h2><p>A steel building can provide a flexible industrial envelope when properly designed, fabricated and installed. Suitability depends on operational needs, site constraints, engineering and whole-life maintenance rather than a universal promise of lower cost or faster delivery. Manufacturing, engineering, warehousing, logistics and commercial operations each bring different clearances, ventilation, storage and material-handling requirements; confirm these against the actual process before selecting a frame.</p>
        <h2>Types, materials and design considerations</h2><p>Project-specific options may include a clear-span PEB structure, multi-bay frame, steel shed, factory shed, godown, workshop shed, mezzanine, roof ventilators, skylights, metal cladding or insulated PUF panels. Material grades, sections, protective coating, fasteners and details should be stated in approved specifications.</p>
        <h2>Foundation, fabrication and erection</h2><p>Foundation requirements depend on geotechnical investigation, groundwater, drainage, loads and column reactions. Confirm whether foundations, anchor bolts, plinths, floor slabs, pits and external hardstandings are included. The typical sequence is site survey, design coordination, approvals, foundation work, shop detailing, fabrication, inspection, transport, erection, roofing and cladding. Structural design and safety planning require qualified professionals.</p>
        <h2>Quality, safety and maintenance</h2><p>Agree inspection records, material traceability, welding or bolting criteria, coating checks, lifting plans, temporary stability, work-at-height controls and site access before work begins. At handover, clarify inspection records, maintenance instructions and responsibilities for the building envelope. Maintain roof drainage, fasteners, sealants and protective coatings through scheduled inspections; repair corrosion or water ingress promptly.</p>
        <h2>Timeline and cost factors</h2><p>There is no fixed construction rate or timeline published here. Span, height, structural loading, soil conditions, foundations, floor, crane, mezzanine, insulation, solar loads, roofing, cladding, transport, erection, approvals and taxes influence the proposal. Weather, late design changes, long-lead materials, site access and utility interfaces can affect programme. Ask for comparable supply-only, fabrication-and-erection or turnkey scope, with exclusions clearly stated.</p>
        <h2>Service locations and project examples</h2><p>Enquiries are welcomed from Puducherry and cities across Tamil Nadu. The Puducherry address is the actual office; other listed places are service areas only. No verified project examples or customer reviews were provided, so none are claimed.</p>
        <div class="button-row">{link('services', 'All services', 'button button-secondary')}{link('cost-guides', 'Cost guides', 'button button-secondary')}{link('request-quote', 'Request a quotation', 'button button-primary')}</div>
        </div></section>
        {faq_html(faqs)}
        {map_section("Puducherry office · service-area enquiries welcome")}
        {contact_form(f"Discuss {service_title.lower()}")}
        """
        extra_schema.append({
            "@context": "https://schema.org",
            "@type": "Service",
            "name": service_title,
            "serviceType": service_title,
            "provider": {"@type": "LocalBusiness", "name": "PEB Steel Industrial Contractor", "telephone": PHONE, "url": url("")},
            "areaServed": ["Puducherry", "Tamil Nadu"],
            "description": description,
        })
    elif kind == "industry":
        industry = data["item"]
        faqs = [
            (f"What steel building suits the {industry[1].lower()} industry?", "The right structure depends on process flow, clearances, equipment, storage, site constraints and the project engineer's design."),
            ("Can the building include a crane, mezzanine or insulated panels?", "These requirements should be defined in the brief and checked by qualified structural and specialist professionals before design and pricing."),
            ("What should be included in an industry project quotation?", "State the building envelope, steel and civil scope, floor duty, fire and services interfaces, erection, approvals, exclusions and taxes."),
        ]
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">{esc(industry[2])} A project-specific PEB or steel building can be assessed after reviewing the operation, site information and required scope.</p>
        <h2>Building requirements to define early</h2><p>Map process and storage zones, material movement, column-free areas, floor loading, equipment foundations, vehicle routes, loading bays, utility corridors and space for future expansion. The operating brief—not a generic building template—should guide the design.</p>
        <h2>PEB solutions for {esc(industry[1].lower())}</h2><p>Options may include a clear-span or multi-bay steel frame, high-bay warehouse, industrial shed, workshop, mezzanine, insulated PUF panel envelope, single-skin cladding, ventilators and skylights. Roof loading for solar, EOT crane requirements and racking must be reviewed in the structural design.</p>
        <h2>Safety, fire and environmental planning</h2><p>Engage the appropriate project professionals for fire strategy, egress, ventilation, process hazards, electrical and mechanical systems, environmental permits and local approvals. Building structure alone does not establish process compliance.</p>
        <h2>Construction and cost considerations</h2><p>Soil data informs foundations; floor needs follow storage and equipment loads. Fabrication, erection, roofing and cladding follow approved drawings and a site-specific safety plan. Budget depends on size, span, height, loading, materials, civil scope, flooring, insulation, access and taxes.</p>
        <p>No customer project examples or testimonials have been supplied for this industry page. Share a brief to discuss a suitable scope.</p>
        <div class="button-row">{link('services/peb-manufacturer', 'PEB manufacturing', 'button button-secondary')}{link('services/warehouse-construction', 'Warehouse construction', 'button button-secondary')}{link('request-quote', 'Request a quotation', 'button button-primary')}</div>
        </div></section>{faq_html(faqs)}{map_section("Puducherry office · industry project enquiries welcome")}{contact_form(f"Plan a {industry[1].lower()} building")}
        """
    elif kind == "location":
        city = data["city"]
        area_names = [a[1] for a in INDUSTRIAL_AREAS if a[2].lower() == city.lower()]
        nearby = ""
        if area_names:
            nearby = "<h2>Industrial-area enquiries</h2><p>Project enquiries may reference these named industrial areas: " + ", ".join(esc(x) for x in area_names) + ". Confirm the current estate name, location and site access when preparing a project brief; these pages do not claim a local branch.</p>"
            for area in INDUSTRIAL_AREAS:
                if area[2].lower() == city.lower():
                    nearby += link(f"locations/{slug(city)}/{area[0]}", area[1], "text-link")
        else:
            nearby = "<h2>Industrial site planning</h2><p>Share the exact estate, industrial area or site address with the enquiry. Industrial park names and boundaries should be confirmed from current local or official records before planning access and logistics.</p>"
        coast_note = "For sites exposed to monsoon winds, intense rain or salt-laden air, confirm the applicable design actions, corrosion protection, roof drainage and maintenance plan with the project engineer." if city.lower() in {"pondicherry", "puducherry", "chennai", "cuddalore", "thoothukudi", "tirunelveli", "nagercoil", "ramanathapuram", "karaikal", "mayiladuthurai", "tiruvarur"} else "Confirm local wind and rainfall design parameters, drainage, soil conditions and transport access for the specific plot; do not assume one set of site conditions applies across a city."
        faqs = [
            (f"Does PEB Steel Industrial Contractor have a branch in {city}?", "The published business office is in Puducherry. This city is a service area only; no local branch address is claimed."),
            (f"What building services are available in {city}?", "Project enquiries can cover PEB buildings, industrial sheds, warehouses, factory buildings, steel fabrication and erection, roofing, cladding and turnkey construction, subject to agreed scope and site feasibility."),
            ("How are local construction requirements assessed?", "Confirm the plot, soil and groundwater information, wind and rainfall criteria, access, utilities, approvals, floor needs and building operation with the project team and qualified professionals."),
        ]
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">PEB Steel Industrial Contractor welcomes enquiries for PEB buildings, industrial sheds, warehouse construction, factory buildings and steel fabrication for projects in {esc(city)}. The actual office is in Puducherry; this is a service-area page, not a local branch listing.</p>
        <h2>Industrial building requirements in {esc(city)}</h2><p>Start with the exact plot location, operating use, site boundaries, truck access, utilities, approvals and future expansion. A local site review should verify soil and groundwater, foundation constraints, drainage, fire access, construction logistics and any nearby operational restrictions.</p>
        {nearby}
        <h2>Building solutions and industries</h2><p>Possible project scopes include a pre-engineered building, industrial shed, PEB warehouse, factory shed, godown, workshop, logistics building, cold storage envelope or commercial steel structure. Define clear span, height, floor loads, storage systems, EOT crane, mezzanine, ventilation, skylights, insulation and solar roof requirements before design.</p>
        <h2>Climate, roofing and materials</h2><p>{esc(coast_note)} Roofing and cladding are selected for site exposure, thermal needs, daylight, water drainage, maintenance and the stored or manufactured product. Coating systems and insulated panels require project-specific specification.</p>
        <h2>Process, programme and cost</h2><p>Project delivery typically includes brief and survey, engineering coordination, approvals, foundation and floor work, steel fabrication, inspection, transport, erection and roof and wall installation. Cost depends on dimensions, design loads, soil, foundation, floor, steel, envelope, logistics, labour, taxes and scope. No fixed rates are published.</p>
        <p>No completed project is claimed for {esc(city)} unless verified project details are later supplied. Nearby estate links identify requested target areas only and should be confirmed for current naming and exact location.</p>
        <div class="button-row">{link('services/industrial-shed-contractor', 'Industrial shed contractor', 'button button-secondary')}{link('services/warehouse-construction', 'Warehouse construction', 'button button-secondary')}{link('request-quote', 'Request a site visit or quote', 'button button-primary')}</div>
        </div></section>{faq_html(faqs)}{map_section("Actual Puducherry office · not a " + city + " branch")}{contact_form(f"Planning a project in {city}?")}
        """
    elif kind == "industrial-area":
        area = data["area"]
        city = area[2]
        faqs = [
            (f"Is there a PEB Steel Industrial Contractor branch at {area[1]}?", "No branch address is claimed here. The listed office is in Puducherry; this page is for service enquiries relating to the named area."),
            ("What information is needed for an industrial-area quotation?", "Share the estate name, plot or gate location, site access rules, building dimensions, use, loads, soil data, services and expected schedule."),
            ("Are local estate names and conditions verified?", "Confirm the current official estate name, boundaries, access requirements and permitted activities with the estate authority before project planning."),
        ]
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">PEB, warehouse, factory shed and steel building enquiries are welcome for projects at or near {esc(area[1])}, {esc(city)}. The business office is in Puducherry; no branch, client, completed project or estate affiliation is claimed.</p>
        <h2>Site-specific industrial construction planning</h2><p>Before estimating, confirm the current estate name and exact plot, permitted use, access hours, vehicle restrictions, utilities, approvals and contractor requirements with the relevant estate authority. Site conditions and rules can vary between plots.</p>
        <h2>Potential building scopes</h2><p>Project discussions can cover PEB manufacturing coordination, industrial shed construction, factory and warehouse buildings, steel fabrication and erection, roofing, cladding, mezzanine floors and EOT crane provisions. Each item requires a defined scope and project-appropriate design.</p>
        <h2>Climate, structure and envelope</h2><p>Verify site wind and rainfall parameters, corrosion exposure, soil, groundwater, drainage and transport route. Roof sheets, wall cladding, insulation, skylights and ventilators should suit the use and maintenance plan. Foundation and structural requirements depend on verified engineering inputs.</p>
        <h2>Quotation and delivery</h2><p>Provide dimensions, clear span, height, floor and equipment loads, soil report, roofing and cladding needs, crane or mezzanine details, solar plans and construction dates. Programme depends on approvals, site readiness, material supply, fabrication, access and weather. No standard rate is assumed.</p>
        <div class="button-row">{link('services/peb-manufacturer', 'PEB manufacturer', 'button button-secondary')}{link('services/steel-fabrication-erection', 'Steel fabrication', 'button button-secondary')}{link('request-quote', 'Request a quotation', 'button button-primary')}</div>
        </div></section>{faq_html(faqs)}{map_section("Puducherry business office · no local branch claimed")}{contact_form(f"Enquire about {area[1]}")}
        """
    elif kind == "blog":
        article = data["item"]
        answer = article[2]
        answer_tail = {
            "what-is-a-peb-building": "The term describes a design and delivery approach, not a guaranteed price, performance level or fixed kit.",
            "how-pre-engineered-buildings-work": "The engineer uses applicable design criteria and verified site inputs; changes after approval may affect cost and programme.",
            "peb-warehouse-cost": "Request separate scope pricing for steel supply, fabrication and erection, foundations, floor, envelope and taxes.",
            "how-peb-cost-is-calculated": "A per-square-foot comparison is useful only when the included work and building performance are equivalent.",
            "steel-rate-per-kg": "Ask whether a quoted rate includes grade, cutting, welding, coating, wastage, transport and erection.",
            "peb-vs-rcc-cost": "Include foundation, usable clear span, height, floors, cladding, fire requirements and lifecycle maintenance in the comparison.",
            "industrial-shed-timeline": "A realistic schedule identifies approvals, design freeze, procurement, civil work, fabrication and erection dependencies.",
            "best-factory-roofing": "Obtain specifications for coating, thickness, insulation, fastener system, warranty terms and maintenance access.",
            "reduce-warehouse-cost": "Do not remove safety, engineering or code requirements to reduce a headline cost.",
            "build-steel-warehouse": "Structural calculations and design must be completed by qualified professionals using project-specific data.",
            "select-peb-manufacturer": "Check references and claims directly; this site does not provide verified project examples or certifications.",
            "peb-vs-conventional-steel": "Compare design basis, connection details, quality controls, erection scope, change process and handover records.",
            "warehouse-land-requirements": "Confirm local setbacks, zoning and fire access with the relevant authorities.",
            "solar-panels-on-peb": "Never assume spare roof capacity; a qualified engineer must verify the complete load path.",
            "factory-shed-eot-crane": "A crane supplier and building engineer should coordinate runway, fatigue, deflection, loads and tolerances.",
            "what-is-mezzanine-floor": "Check local building and fire requirements, occupancy, live loads, stairs and accessibility.",
            "clear-span-warehouse": "The widest span is not automatically the most economical layout; compare internal circulation and structural scheme.",
            "what-are-puf-panels": "Panel thickness, joints, fire properties and thermal performance depend on the selected product and intended use.",
            "plan-cold-storage": "Use refrigeration, fire, process and envelope specialists to coordinate design and commissioning.",
            "cyclone-resistant-shed": "Do not use a generic wind speed or detail; use verified local design parameters and applicable codes.",
            "what-is-is-800": "The design basis and the applicable code edition should be recorded in the project documents.",
            "turbo-ventilators-skylights": "Check roof structure, weather sealing, fall protection, daylight distribution and maintenance access.",
            "steel-shed-foundation": "Do not select a foundation type based only on building size or a typical detail.",
            "peb-building-lifespan": "Ask for maintenance guidance for coatings, roof seals, fasteners, gutters and structural connections.",
            "steel-fabrication-erection": "Fabrication and erection must follow approved drawings, inspection requirements and site safety plans.",
            "protect-steel-corrosion": "Coating selection and repair methods should follow the manufacturer's and project specifications.",
            "coastal-industrial-building": "Confirm exposure classification and corrosion protection with the design team.",
            "puf-panels-vs-metal-sheets": "Compare installed system performance, joints, lifecycle maintenance and operating energy needs.",
            "peb-quotation-information": "A complete brief reduces assumptions but does not replace surveys, engineering or approvals.",
        }.get(article[0], "")
        faqs = [
            ("Can I use a standard figure for every project?", "No. Project location, design, foundations, materials, scope and approvals change the result."),
            ("Who should approve structural assumptions?", "A qualified engineer with project-specific site and loading information."),
            ("How can I get a project-specific answer?", "Share the location, use, dimensions and requirements through the quotation form."),
        ]
        content = f"""
        <article class="section"><div class="container article-body"><p class="answer-first">{esc(answer)}</p><p>{esc(answer_tail)}</p>
        <h2>What to check before you decide</h2><p>Start with the actual operation and site: building dimensions, clear span, height, wind exposure, soil data, access, floor duty, storage and utilities. Identify responsibilities for design, approvals and specialist systems. For an industrial shed, warehouse or factory, these inputs help compare proposals on a like-for-like basis.</p>
        <h2>Cost, construction and safety</h2><p>Cost can include steel, fabrication, coating, foundations, flooring, roof and wall sheets, insulation, transport, erection, labour and taxes. Crane systems, mezzanines, solar loads, ventilation and skylights must be part of the design brief. Construction sequence depends on approvals, site readiness, procurement, weather and safe access. Never substitute generic structural calculations for a qualified engineering assessment.</p>
        <h2>Project checklist</h2><ul><li>Record location, plot boundaries, access and site investigation information.</li><li>Confirm intended use, dimensions, clear height, span and future expansion needs.</li><li>List equipment, floor loads, cranes, mezzanines, solar and envelope requirements.</li><li>Separate design, civil, steel, erection and building-envelope responsibilities.</li><li>Compare proposals on a matching scope and have structural assumptions reviewed.</li></ul>
        <h2>Practical next step</h2><p>{esc(answer_tail)} For a project-specific scope, share the plot location, approximate dimensions, use, expected dates and key requirements.</p>
        <div class="article-related"><h2>Related resources</h2>{link('services/peb-manufacturer', 'PEB manufacturer services')}{link('cost-guides', 'Cost and pricing guides')}{link('cost-calculator', 'Area and specification calculator')}{link('request-quote', 'Request a quotation')}</div>
        </div></article>{faq_html(faqs)}{contact_form("Discuss your building brief")}
        """
        extra_schema.append({
            "@context": "https://schema.org",
            "@type": ["Article", "BlogPosting"],
            "headline": article[1],
            "description": answer,
            "mainEntityOfPage": url(path),
            "author": {"@type": "Organization", "name": "PEB Steel Industrial Contractor"},
            "publisher": {"@type": "Organization", "name": "PEB Steel Industrial Contractor"},
        })
    elif kind == "cost-guide":
        faqs = [
            ("Do you publish PEB construction cost per sq ft?", "No approved rates were supplied. Request a quotation based on project dimensions, site conditions and agreed scope."),
            ("Is PEB rate per kg a complete building price?", "No. It may exclude engineering, fabrication, coating, transport, erection, foundations, roofing, cladding, flooring and taxes."),
            ("Can I compare supply-only and turnkey rates?", "Yes, after listing included and excluded work, design responsibility, material specification, erection, civil work and taxes for each offer."),
        ]
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">{esc(data["description"])}</p>
        <h2>What changes building cost?</h2><p>Building area is length × width, but area alone does not determine the price. Span, eave height, column spacing, steel quantity from engineering, material grade, design loads and corrosion protection affect the frame. Soil conditions, foundation design, floor thickness and duty, site preparation and drainage affect civil work.</p>
        <p>Roofing and cladding depend on sheet or panel specification, insulation, skylights, turbo ventilators, gutters, wall area and solar roof load. EOT cranes, mezzanines, cold-storage PUF panels, fire and service interfaces, transport distance, fabrication, erection labour and taxes also affect the total.</p>
        <h2>Compare scope, not headline rates</h2><p>Separate supply-only steel, fabrication, fabrication and erection, steel structure with roofing, and complete turnkey construction. A quoted <strong>PEB rate per kg</strong> or <strong>pre-engineered building steel rate per kg</strong> is not directly comparable to a turnkey amount.</p>
        <p>Request a written scope for <strong>PEB construction cost per sq ft</strong>, <strong>industrial shed construction cost per sq ft</strong>, <strong>warehouse construction cost per sq ft</strong>, <strong>PEB warehouse construction cost per sq ft</strong>, <strong>turnkey warehouse construction rate per sq ft</strong>, <strong>factory shed fabrication and erection cost per sq ft</strong>, <strong>godown shed construction cost per sq ft</strong> and <strong>industrial roofing shed work rate per sq ft</strong>. Each should identify building area basis, taxes, exclusions and design assumptions.</p>
        <h2>PEB vs RCC cost</h2><p>For a meaningful <strong>PEB vs RCC cost</strong> or <strong>PEB structure vs RCC building construction cost</strong> comparison, hold use, clear height, floor, foundations, envelope, fire provisions and completion scope constant. Compare construction cost and operating requirements rather than assuming either system is always cheaper.</p>
        <h2>Get a project-specific estimate</h2><p>No rate or steel quantity is invented on this site. Use the calculator to organize specifications and area; then request a customized quotation. Structural quantities and design loads require qualified engineering assessment.</p>
        <div class="button-row">{link('cost-calculator', 'Open cost calculator', 'button button-secondary')}{link('request-quote', 'Request a quotation', 'button button-primary')}{link('blog/peb-vs-rcc-cost', 'Read PEB vs RCC guide', 'text-link')}</div>
        </div></section>{faq_html(faqs)}{contact_form("Request a project-specific cost estimate")}
        """
    elif kind == "calculator":
        faqs = [
            ("Does the calculator provide a construction price?", "No. Approved rates are not configured. It calculates floor area and organizes your selected requirements for a quotation."),
            ("Does it calculate steel quantity or structural loads?", "No. Steel quantities and structural calculations require project-specific information and qualified engineering."),
            ("How can I send my requirements?", "Use the WhatsApp action to open a pre-filled message, review it and tap send in WhatsApp, or use the quotation form."),
        ]
        content = """
        <section class="section"><div class="container calculator-layout"><div><p class="answer-first">Enter basic dimensions and requirements to calculate floor area and prepare an enquiry. Approved pricing rates are unavailable, so no cost range, steel quantity or engineering output is generated.</p>
          <form id="calculator-form" class="lead-form calculator-form">
            <div class="form-grid">
            <label>Project location <input name="location" required></label>
            <label>Building type <select name="building_type" required><option>Industrial shed</option><option>Warehouse</option><option>Factory</option><option>Godown</option><option>Cold storage</option><option>Logistics warehouse</option><option>Commercial shed</option><option>Workshop</option></select></label>
            <label>Length (ft) <input name="length" type="number" min="1" step="any" required></label>
            <label>Width (ft) <input name="width" type="number" min="1" step="any" required></label>
            <label>Building height (ft) <input name="height" type="number" min="1" step="any"></label>
            <label>Clear span (ft) <input name="span" type="number" min="1" step="any"></label>
            <label>Roofing material <select name="roofing"><option>Not selected</option><option>Metal sheet</option><option>Insulated panel</option><option>To be discussed</option></select></label>
            <label>Wall cladding <select name="cladding"><option>Not selected</option><option>Metal cladding</option><option>PUF panels</option><option>Partial cladding</option><option>To be discussed</option></select></label>
            <label>Foundation <select name="foundation"><option>To be assessed</option><option>Required</option><option>Existing / assess</option></select></label>
            <label>Flooring <select name="flooring"><option>To be assessed</option><option>Required</option><option>Existing / assess</option></select></label>
            <label>Mezzanine <select name="mezzanine"><option>No / not decided</option><option>Yes</option></select></label>
            <label>EOT crane <select name="crane"><option>No / not decided</option><option>Yes</option></select></label>
            <label>Solar roof load <select name="solar"><option>No / not decided</option><option>Yes</option></select></label>
            <label>Ventilation / skylights <input name="ventilation" placeholder="If required"></label>
            <label>Project starting date <input name="start_date" type="date"></label>
            <label class="form-wide">Additional requirements <textarea name="additional" rows="4"></textarea></label>
            </div>
            <div class="button-row"><button class="button button-primary" type="submit">Calculate Estimate</button><button class="button button-secondary" id="calculator-reset" type="reset">Reset</button></div>
            </form>
        </div><aside class="estimate-panel" aria-live="polite"><p class="eyebrow">Preliminary planning only</p><h2>Your project brief</h2><p>Complete the inputs and select “Calculate Estimate”.</p><div id="estimate-result"></div><p class="disclaimer">This tool does not calculate price, steel quantities, structural design or foundation requirements. Final scope and design require project-specific review by qualified professionals.</p><div id="calculator-actions" class="button-row" hidden><a id="calc-whatsapp" class="button button-whatsapp" href="#" target="_blank" rel="noopener">Send on WhatsApp</a><a class="button button-secondary" href="tel:+919442277471">Call Now</a><a class="button button-primary" href="{esc(route('request-quote'))}">Request Quote</a></div></aside></div>
        </section>"""
    elif kind == "projects":
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">No verified project records, locations, customer names, specifications, project photographs or videos were provided. This page intentionally contains no invented completed or ongoing work.</p>
        <h2>Project information we can publish after verification</h2><p>Each genuine project entry can document project name, location, industry, building type, area, customer brief, challenges, materials, foundation, fabrication, erection, roofing, cladding, timeline and status. Before, during and after media and testimonials should be published only with permission and accurate captions.</p>
        <p>Illustrative imagery is labeled and is not represented as a company project. Customer reviews are available through the official Google Business Profile link.</p>
        <div class="button-row"><a class="button button-secondary" href="{esc(REVIEW_URL)}" target="_blank" rel="noopener">View Google Reviews</a>{link('request-quote', 'Discuss your project', 'button button-primary')}</div>
        </div></section>{map_section("Puducherry office")}{contact_form("Share a project brief")}
        """
        faqs = [("Are these completed projects?", "No project case studies are published because verified project details were not supplied."), ("Can I submit a project for a case study?", "Contact the business directly. Project details, images and testimonials should only be published with appropriate customer permission.")]
    elif kind == "reviews":
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">No customer review text, names or ratings were supplied for this website. Read current reviews directly on the business's Google profile.</p>
        <p>We do not create testimonials, star ratings or review schema. Google review content is controlled by Google and may change.</p>
        <div class="button-row"><a class="button button-primary" href="{esc(GBP)}" target="_blank" rel="noopener">View Google Business Profile</a><a class="button button-secondary" href="{esc(REVIEW_URL)}" target="_blank" rel="noopener">Write a Google Review</a></div>
        </div></section>{map_section("Puducherry office")}
        """
    elif kind == "faqs":
        content = faq_html(FAQS) + contact_form("Still have a project question?")
        faqs = FAQS
    elif kind == "contact":
        content = f"""
        <section class="section"><div class="container contact-intro"><div><p class="answer-first">Contact PEB Steel Industrial Contractor about a PEB building, industrial shed, warehouse, factory, steel fabrication, roofing or turnkey construction enquiry.</p>
        <p><strong>Phone:</strong> <a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a></p><p><strong>WhatsApp:</strong> <a href="{esc(WHATSAPP)}" target="_blank" rel="noopener">Start a conversation</a></p><p><strong>Office:</strong> {esc(ADDRESS)}</p>
        <p><a href="{esc(GBP)}" target="_blank" rel="noopener">Google Business Profile</a> · <a href="{esc(MAPS_DIRECTIONS)}" target="_blank" rel="noopener">Directions</a> · <a href="{esc(REVIEW_URL)}" target="_blank" rel="noopener">Google Reviews</a></p></div><div class="contact-actions"><a class="button button-primary" href="{esc(PHONE_LINK)}">Call Now</a><a class="button button-whatsapp" href="{esc(WHATSAPP)}" target="_blank" rel="noopener">WhatsApp Enquiry</a>{link('request-quote', 'Request a Site Visit', 'button button-secondary')}</div></div></section>
        {map_section("Our actual Puducherry office")}{contact_form("Send project details")}
        """
    elif kind == "quote":
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">Request a project quotation or site visit by sharing the location, service, building dimensions and key requirements. A quotation is prepared only after scope and assumptions are reviewed.</p><p>There are no fixed rates or automatic estimates on this website. The form opens a message in WhatsApp; review it and press Send to deliver it.</p><p>For immediate contact call <a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a> or use WhatsApp directly.</p></div></section>
        {contact_form("Request a project quotation or site visit")}
        """
    elif kind == "about":
        content = f"""
        <section class="section"><div class="container narrow"><p class="answer-first">PEB Steel Industrial Contractor serves industrial steel building and construction enquiries from its Puducherry office.</p>
        <p>Project discussions cover PEB manufacturing, industrial sheds, warehouse construction, factory buildings, steel fabrication and erection, roofing and cladding, and turnkey construction. Project scope and responsibilities are confirmed individually.</p>
        <h2>How we approach a building brief</h2><p>Start with how the building will operate. Confirm site conditions, use, dimensions, equipment, loads, access, approvals and future needs. Define design and construction responsibilities in writing and use qualified professionals for engineering and safety.</p>
        <h2>Service coverage</h2><p>Enquiries are accepted for Puducherry and cities across Tamil Nadu. The address and map on this website identify the actual office only; listed cities are not branch locations.</p>
        <p>No credentials, awards, project counts or customer claims are asserted because verified supporting information was not supplied.</p>
        <div class="button-row">{link('services', 'Explore services', 'button button-secondary')}{link('request-quote', 'Discuss a project', 'button button-primary')}</div>
        </div></section>{map_section("Actual office location")}
        """
    elif kind == "locations-index":
        cards = [(city_route_slug(city), "Puducherry" if city_route_slug(city) == "puducherry" else ("Tiruchirappalli" if city_route_slug(city) == "tiruchirappalli" else city), f"PEB and industrial construction enquiries for {city}. Service area only; the Puducherry office is the actual business address.") for city in CITIES if city_route_slug(city) == slug(city)]
        content = f"""
        <section class="section"><div class="container"><p class="answer-first">PEB Steel Industrial Contractor welcomes project enquiries across Puducherry and Tamil Nadu. The address shown is the actual Puducherry office; other places listed are service areas only.</p><h2>City service areas</h2>{tiles(cards, 'locations')}<h2 class="section-subhead">Industrial-area enquiry pages</h2>
        <div class="card-grid">{''.join(f'<article class="card"><h3>{link(f"locations/{slug(a[2])}/{a[0]}", a[1])}</h3><p>Service enquiries relating to {esc(a[1])}, {esc(a[2])}. Confirm current name, boundaries and access with the relevant authority.</p></article>' for a in INDUSTRIAL_AREAS)}</div>
        </div></section>{map_section("Actual Puducherry office")}
        """
    elif kind == "services-index":
        content = f'<section class="section"><div class="container"><p class="answer-first">Explore PEB manufacturing, industrial shed construction, warehouse and factory building, steel fabrication and erection, roofing, cold storage and turnkey industrial project services.</p>{tiles(SERVICES, "services")}</div></section>{contact_form("Discuss your required service")}'
    elif kind == "industries-index":
        content = f'<section class="section"><div class="container"><p class="answer-first">Review building requirements by operation. Final PEB and steel structure solutions depend on site, process, equipment, floor loads, fire strategy and qualified engineering.</p>{tiles(INDUSTRIES, "industries")}</div></section>{contact_form("Tell us about your operation")}'
    elif kind == "blog-index":
        entries = [(p[0], p[1], p[2]) for p in BLOGS]
        content = f'<section class="section"><div class="container"><p class="answer-first">Practical answers to common questions about PEB buildings, sheds, warehouse construction, cost, steel, roofing, foundations and project planning.</p>{tiles(entries, "blog")}</div></section>'
    elif kind == "cost-index":
        entries = [(p[0], p[1], p[2]) for p in COST_GUIDES]
        content = f'<section class="section"><div class="container"><p class="answer-first">Cost guidance explains the variables and scope needed for a comparable quotation. No unapproved rates are published.</p>{tiles(entries, "cost-guides")}{link("cost-calculator", "Open the cost calculator →", "button button-primary")}</div></section>'
    elif kind == "legal":
        if data["legal"] == "privacy":
            content = f"""
            <section class="section"><div class="container narrow"><p class="answer-first">This website does not submit or store form data on a server. Form entries stay in your browser and are placed in a WhatsApp message only after you choose to continue; the message is delivered only if you press Send in WhatsApp.</p>
            <h2>Information and use</h2><p>When you choose to contact the business by phone, WhatsApp, email or another channel, that channel may process information under its own terms and privacy practices. Share only information needed to discuss your project.</p>
            <h2>Cookies and analytics</h2><p>No analytics or advertising tracking is configured on this static website.</p>
            <h2>Your choices and contact</h2><p>You can contact the business by phone at <a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a> to ask about information you have sent. This page is general website information and should be reviewed for legal requirements before use.</p>
            </div></section>"""
        else:
            content = f"""
            <section class="section"><div class="container narrow"><p class="answer-first">Website content is general project information and is not an engineering specification, construction offer, contract or guarantee.</p>
            <h2>Project proposals</h2><p>Final price, scope, materials, programme, design responsibilities, approvals, warranties and exclusions are established only in a written project proposal or contract accepted by the parties.</p>
            <h2>Engineering and safety</h2><p>Structural loads, foundations, code compliance, site safety and specialist systems require project-specific review and approval by qualified professionals. Do not rely on website examples or calculator outputs as engineering advice.</p>
            <h2>External services</h2><p>Links to Google Maps, Google Business Profile and WhatsApp are operated by third parties. Their availability and terms are outside this website's control.</p>
            <h2>Questions</h2><p>Contact <a href="{esc(PHONE_LINK)}">{esc(PHONE)}</a>. These general terms should be reviewed by a qualified legal professional before publication as formal terms.</p>
            </div></section>"""
    else:
        content = '<section class="section"><div class="container narrow"><p>Page content is being prepared.</p></div></section>'
    return content, faqs, extra_schema


def render_page(path: str, data: dict) -> str:
    title = data["title"]
    description = data["description"]
    canonical = url(path)
    home_image = f"{SITE_URL}/assets/industrial-building.svg"
    crumbs, crumb_schema = breadcrumbs(path, title)
    content, faqs, extra_schema = page_content(data["kind"], data, path)
    schema = [office_schema(), {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "PEB Steel Industrial Contractor",
        "url": url(""),
        "telephone": PHONE,
        "address": OFFICE_ADDRESS,
        "sameAs": [GBP],
    }, {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "PEB Steel Industrial Contractor",
        "url": url(""),
    }, {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": description,
        "url": canonical,
    }, crumb_schema] + extra_schema
    if data["kind"] in {"home", "services-index", "industries-index", "locations-index", "blog-index", "cost-index", "projects"}:
        schema.append({
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "url": canonical,
            "description": description,
        })
    if data["kind"] == "home":
        schema.append({
            "@context": "https://schema.org",
            "@type": "ImageObject",
            "contentUrl": home_image,
            "caption": "Illustrative industrial structure image; not a company project",
        })
    if faqs:
        schema.append(faqs_schema(faqs))
    verify_google = os.environ.get("GOOGLE_SITE_VERIFICATION", "")
    verify_bing = os.environ.get("BING_SITE_VERIFICATION", "")
    verifications = (
        f'<meta name="google-site-verification" content="{esc(verify_google)}">' if verify_google else ""
    ) + (
        f'<meta name="msvalidate.01" content="{esc(verify_bing)}">' if verify_bing else ""
    )
    return f"""<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title><meta name="description" content="{esc(description)}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:type" content="{'article' if data['kind'] == 'blog' else 'website'}"><meta property="og:site_name" content="PEB Steel Industrial Contractor">
  <meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}"><meta property="og:image" content="{esc(home_image)}">
  <meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}"><meta name="twitter:image" content="{esc(home_image)}">
  {verifications}
  <link rel="icon" type="image/svg+xml" href="{esc(asset_url('assets/favicon.svg'))}">
  <link rel="stylesheet" href="{esc(asset_url('assets/site.css'))}">
  {schema_script(schema)}
</head><body>
{header()}
<main id="main">
  <div class="container">{crumbs}</div>
  {('<section class="page-heading"><div class="container"><p class="eyebrow">PEB Steel Industrial Contractor</p><h1>' + esc(data['h1']) + '</h1><p>' + esc(description) + '</p></div></section>') if data.get('h1') else ''}
  {content}
  {cta("Planning an industrial building?", "Request a quotation for a PEB building, industrial shed, warehouse or factory project.")}
</main>
{footer()}
<script src="{esc(asset_url('assets/site.js'))}" defer></script>
</body></html>"""


def write_page(path: str, data: dict) -> None:
    destination = OUT / path / "index.html" if path else OUT / "index.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_page(path, data), encoding="utf-8")


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    pages: dict[str, dict] = {}

    def add(path: str, kind: str, title: str, description: str, h1: str | None = None, **kwargs: object) -> None:
        pages[path] = {
            "kind": kind, "title": title, "description": description,
            "h1": title if h1 is None else h1, **kwargs,
        }

    add("", "home", "PEB Manufacturer & Industrial Steel Building Contractor | Puducherry", "PEB Steel Industrial Contractor provides PEB manufacturing, industrial sheds, warehouse construction, factory buildings, steel fabrication and turnkey construction in Puducherry and Tamil Nadu.", h1="")
    add("about", "about", "About PEB Steel Industrial Contractor | Puducherry", "Learn about PEB Steel Industrial Contractor, its Puducherry office, industrial building services and project enquiry process.")
    add("services", "services-index", "Industrial Steel Building Services | PEB Steel Industrial Contractor", "Explore PEB manufacturing, industrial shed construction, warehouse and factory building, steel fabrication, roofing, cold storage and turnkey construction services.")
    for item in SERVICES:
        add(f"services/{item[0]}", "service", f"{item[1]} | PEB Steel Industrial Contractor", f"{item[2]} Enquire about project-specific {item[1].lower()} in Puducherry and Tamil Nadu.", item[1], item=item)
    add("industries", "industries-index", "Industries Served | PEB Steel Industrial Contractor", "Industrial steel building solutions for manufacturing, automotive, textile, engineering, logistics, warehousing, food processing and other industries.")
    for item in INDUSTRIES:
        add(f"industries/{item[0]}", "industry", f"{item[1]} Steel Buildings & PEB Solutions | PEB Steel Industrial Contractor", f"Explore project-specific steel building and PEB requirements for {item[1].lower()} operations, with site, floor, envelope and equipment considerations.", f"PEB & Steel Building Solutions for {item[1]}", item=item)
    add("locations", "locations-index", "Puducherry & Tamil Nadu Service Locations | PEB Steel", "PEB manufacturing, industrial shed, warehouse and factory construction enquiries across Puducherry, Chennai and cities in Tamil Nadu.")
    city_names = set()
    for city in CITIES:
        city_slug = city_route_slug(city)
        if city_slug != slug(city):
            continue
        if city_slug in city_names:
            continue
        city_names.add(city_slug)
        canonical_city = "Puducherry" if city_slug == "pondicherry" else city
        add(f"locations/{city_slug}", "location", f"PEB Manufacturer & Industrial Shed Contractor in {canonical_city}", f"PEB building, warehouse, industrial shed and factory construction enquiries for {canonical_city}. Service area only; the actual business office is in Puducherry.", f"PEB Manufacturer & Industrial Shed Contractor in {canonical_city}", city=canonical_city)
    for area in INDUSTRIAL_AREAS:
        city_slug = slug(area[2])
        add(f"locations/{city_slug}/{area[0]}", "industrial-area", f"PEB & Industrial Shed Contractor near {area[1]} | {area[2]}", f"PEB, warehouse, factory shed and steel building enquiries relating to {area[1]}, {area[2]}. No local branch or estate affiliation is claimed.", f"Industrial Steel Building Enquiries for {area[1]}", area=area)
    add("projects", "projects", "Industrial Steel Building Projects | PEB Steel Industrial Contractor", "Project information and case studies for PEB buildings, warehouses and industrial sheds. Verified project details are added only when provided.")
    add("projects/ongoing", "projects", "Ongoing Projects | PEB Steel Industrial Contractor", "Ongoing project details will be published only when verified information and publication permission are available.")
    add("projects/completed", "projects", "Completed Projects | PEB Steel Industrial Contractor", "Completed project details will be published only when genuine project records and publication permission are available.")
    add("case-studies", "projects", "Industrial Construction Case Studies | PEB Steel Industrial Contractor", "Verified industrial construction case studies, project scope and outcomes. No unverified project claims are published.")
    add("blog", "blog-index", "Industrial Building Guides & PEB Articles | PEB Steel", "Practical guides to PEB buildings, industrial sheds, warehouses, costs, steel, roofing and construction planning.")
    for item in BLOGS:
        add(f"blog/{item[0]}", "blog", f"{item[1]} | PEB Steel Industrial Contractor", f"{item[2]} Learn what to check for a project-specific industrial building decision.", item=item)
    add("cost-guides", "cost-index", "PEB, Industrial Shed & Warehouse Cost Guides", "Understand PEB construction cost, industrial shed and warehouse pricing factors, scope options and quotation requirements without assumed rates.")
    for item in COST_GUIDES:
        add(f"cost-guides/{item[0]}", "cost-guide", f"{item[1]} | PEB Steel Industrial Contractor", item[2], item=item)
    add("cost-calculator", "calculator", "PEB Construction Cost Calculator | Area & Project Scope", "Calculate proposed building floor area and organize PEB project requirements. No unapproved rates, steel quantities or structural estimates are generated.")
    add("customer-reviews", "reviews", "Google Customer Reviews | PEB Steel Industrial Contractor", "Read current reviews on the official Google Business Profile. No ratings or testimonial text are reproduced without verified source material.")
    add("faqs", "faqs", "PEB, Warehouse & Industrial Shed FAQs | PEB Steel", "Answers to common questions about PEB buildings, industrial sheds, cost, project scope, site visits and engineering.")
    add("contact", "contact", "Contact PEB Steel Industrial Contractor | Puducherry", f"Call {PHONE}, enquire on WhatsApp or find the PEB Steel Industrial Contractor office in Puducherry.")
    add("request-quote", "quote", "Request a PEB, Warehouse or Industrial Shed Quote", "Request a project-specific construction quotation or site visit. Share project location, service, dimensions and requirements.")
    add("privacy-policy", "legal", "Privacy Policy | PEB Steel Industrial Contractor", "How this website handles enquiry form data, WhatsApp links, contact information and privacy choices.", legal="privacy")
    add("terms-and-conditions", "legal", "Terms & Conditions | PEB Steel Industrial Contractor", "General terms for website information, project quotations, engineering review and third-party links.", legal="terms")

    for path, data in pages.items():
        write_page(path, data)

    assets = OUT / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "assets" / "site.css", assets / "site.css")
    shutil.copy(ROOT / "assets" / "site.js", assets / "site.js")
    shutil.copy(ROOT / "assets" / "industrial-building.svg", assets / "industrial-building.svg")
    shutil.copy(ROOT / "assets" / "favicon.svg", assets / "favicon.svg")
    (OUT / "404.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page not found | PEB Steel Industrial Contractor</title><link rel="stylesheet" href="'
        + asset_url("assets/site.css")
        + '"><main class="container narrow error-page"><h1>Page not found</h1><p>The page may have moved or the address may be incorrect.</p><a class="button button-primary" href="'
        + route("")
        + '">Return to home</a></main></html>',
        encoding="utf-8",
    )
    sitemap_urls = [url(path) for path in pages]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{esc(item)}</loc></url>\n" for item in sitemap_urls
    ) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    robots = f"User-agent: *\nAllow: /\nDisallow: {asset_url('keyword-map.json')}\nSitemap: {SITE_URL}/sitemap.xml\n"
    (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    llms = f"""# PEB Steel Industrial Contractor

> PEB and industrial steel building construction enquiries from Puducherry, India.

## Business
- Name: PEB Steel Industrial Contractor
- Phone: {PHONE}
- WhatsApp: {WHATSAPP}
- Office: {ADDRESS}
- Google Business Profile: {GBP}

## Services
{chr(10).join(f'- {item[1]}: {url(f"services/{item[0]}")}' for item in SERVICES)}

## Important pages
- Home: {url("")}
- About: {url("about")}
- Services: {url("services")}
- Industries: {url("industries")}
- Locations: {url("locations")}
- Projects: {url("projects")}
- Blog: {url("blog")}
- Cost guides: {url("cost-guides")}
- Cost calculator: {url("cost-calculator")}
- Contact: {url("contact")}
- Request a quote: {url("request-quote")}

## Accuracy
- The Puducherry address is the actual office; other listed locations are service areas, not branches.
- No project portfolios, customer testimonials, published prices or certifications were supplied.
- The calculator reports area and requirements only; it does not estimate price, steel quantity or structural design.
- Structural design, loads, foundations, safety and code compliance require project-specific assessment by qualified professionals.
"""
    (OUT / "llms.txt").write_text(llms, encoding="utf-8")
    flattened_keywords = {
        term: f"/{target.strip('/')}/"
        for target, terms in KEYWORD_GROUPS.items()
        for term in terms
    }
    informational = {
        "What is a PEB building?": "/blog/what-is-a-peb-building/",
        "How does a pre-engineered building work?": "/blog/how-pre-engineered-buildings-work/",
        "How much does a PEB warehouse cost?": "/blog/peb-warehouse-cost/",
        "How is PEB construction cost calculated?": "/blog/how-peb-cost-is-calculated/",
        "What is the steel rate per kg?": "/blog/steel-rate-per-kg/",
        "Is PEB cheaper than RCC?": "/blog/peb-vs-rcc-cost/",
        "How long does industrial shed construction take?": "/blog/industrial-shed-timeline/",
        "Which roofing sheet is best for factories?": "/blog/best-factory-roofing/",
        "How to reduce warehouse construction costs?": "/blog/reduce-warehouse-cost/",
        "How to build a pre-engineered steel warehouse?": "/blog/build-steel-warehouse/",
        "How to select a PEB manufacturer?": "/blog/select-peb-manufacturer/",
        "PEB vs conventional steel buildings": "/blog/peb-vs-conventional-steel/",
        "How much land is required for a warehouse?": "/blog/warehouse-land-requirements/",
        "Can PEB buildings support solar panels?": "/blog/solar-panels-on-peb/",
        "How to plan a factory shed with an EOT crane?": "/blog/factory-shed-eot-crane/",
        "What is a mezzanine floor?": "/blog/what-is-mezzanine-floor/",
        "What is a clear span warehouse?": "/blog/clear-span-warehouse/",
        "What are PUF insulated panels?": "/blog/what-are-puf-panels/",
        "How to plan a cold storage warehouse?": "/blog/plan-cold-storage/",
        "How to design a cyclone-resistant industrial shed?": "/blog/cyclone-resistant-shed/",
        "What is IS 800?": "/blog/what-is-is-800/",
        "What are turbo ventilators and skylights?": "/blog/turbo-ventilators-skylights/",
        "What foundation is required for a steel shed?": "/blog/steel-shed-foundation/",
        "What is the lifespan of a PEB building?": "/blog/peb-building-lifespan/",
        "What is steel fabrication and erection?": "/blog/steel-fabrication-erection/",
        "How to protect steel from corrosion?": "/blog/protect-steel-corrosion/",
        "How to plan a coastal industrial building?": "/blog/coastal-industrial-building/",
        "PUF panels vs metal sheets": "/blog/puf-panels-vs-metal-sheets/",
        "What information is needed for a PEB quotation?": "/blog/peb-quotation-information/",
    }
    keyword_map = {
        "services_buildings_and_advanced": {
            key: value for key, value in flattened_keywords.items()
            if value.startswith("/services/")
        },
        "cost_and_pricing": {
            key: value for key, value in flattened_keywords.items()
            if value.startswith("/cost-guides/") or key == "PEB vs RCC cost"
        },
        "informational": informational,
        "industries": {item[1]: f"/industries/{item[0]}/" for item in INDUSTRIES},
        "cities": {city: f"/locations/{city_route_slug(city)}/" for city in CITIES},
        "industrial_areas": {item[1]: f"/locations/{slug(item[2])}/{item[0]}/" for item in INDUSTRIAL_AREAS},
    }
    (OUT / "keyword-map.json").write_text(json.dumps(keyword_map, ensure_ascii=False, indent=2), encoding="utf-8")
    missing_keyword_targets = set(KEYWORD_GROUPS) - pages.keys()
    if missing_keyword_targets:
        raise ValueError(f"Keyword map points to pages that are not generated: {sorted(missing_keyword_targets)}")
    (OUT / "CNAME").unlink(missing_ok=True)
    print(f"Built {len(pages)} static pages into {OUT}")


if __name__ == "__main__":
    main()
