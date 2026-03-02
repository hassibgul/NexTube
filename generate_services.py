import os

services = [
    {
        "filename": "service-automation.html",
        "title": "YouTube Channel Automation",
        "description": "Complete end-to-end management of your cash cow channel, scaling passive income streams effortlessly.",
        "html_title": "YouTube Automation Services | NexTube",
        "hero_heading": "Ultimate <span class=\"gradient-text\">YouTube Automation</span>",
        "hero_sub": "The 2026 standard for hands-free cash cow channels.",
        "content_blocks": [
            {
                "heading": "The 2026 YouTube Algorithm Shift",
                "text": "In 2026, the YouTube algorithm no longer rewards pure volume. It demands hyper-retention, deep session time, and exact viewer satisfaction. Our complete automation service is built from the ground up to satisfy these exact metrics. We don't just upload videos; we engineer digital assets that compound over time."
            },
            {
                "heading": "End-to-End Hands-Free Management",
                "text": "From initial market research and high-CPM niche selection to scriptwriting, voiceover, editing, and publishing. We handle 100% of the production cycle. Your only job is to review the analytics and collect the ad revenue."
            },
            {
                "heading": "Why Our Automation Wins",
                "text": "We utilize proprietary AI trend-spotting tools combined with elite human talent. This hybrid approach ensures that every video produced is highly relevant to current US market trends, features a devastatingly effective 3-second hook, and keeps viewers engaged until the very end."
            }
        ],
        "benefits": ["100% Passive Income", "Dedicated Channel Manager", "Data-Driven Niche Selection", "Full Copyright Compliance"]
    },
    {
        "filename": "service-video-production.html",
        "title": "Premium Video Production",
        "description": "High-retention, cinematic video editing designed to captivate American audiences.",
        "html_title": "Video Production Services | NexTube",
        "hero_heading": "Cinematic <span class=\"gradient-text\">Video Production</span>",
        "hero_sub": "Hyper-retention editing engineered for the modern viewer.",
        "content_blocks": [
            {
                "heading": "Mastering the Modern Attention Span",
                "text": "The latest YouTube algorithm heavily prioritizes 'Average View Duration' (AVD). Our video production team specializes in hyper-retention editing. We use dynamic pacing, constant visual pattern interrupts, and cinematic sound design to ensure viewers never get bored."
            },
            {
                "heading": "Hollywood-Grade Editing for YouTube",
                "text": "We utilize top-tier stock footage, custom motion graphics, and advanced color grading. This elevates the perceived value of your content, attracting a premium audience and higher CPM advertisers."
            },
            {
                "heading": "The Power of Sound Design",
                "text": "Visuals are only half the battle. Our editors layer immersive sound effects and perfectly timed musical cues to manipulate viewer emotions, creating a documentary-level experience that keeps them hooked for 10+ minutes."
            }
        ],
        "benefits": ["Dynamic Pattern Interrupts", "Advanced Motion Graphics", "Cinematic Sound Design", "4K Ultra HD Export"]
    },
    {
        "filename": "service-topic-research.html",
        "title": "Topic Research",
        "description": "Data-driven topic selection leveraging US trends for maximum algorithmic reach.",
        "html_title": "YouTube Topic Research | NexTube",
        "hero_heading": "Data-Driven <span class=\"gradient-text\">Topic Research</span>",
        "hero_sub": "Stop guessing. We find the viral topics before your competitors do.",
        "content_blocks": [
            {
                "heading": "Predictive Viral Research",
                "text": "Our research process goes far beyond simple keyword searching. We use advanced analytics to spot rising trends in the US market before they peak. By entering topics at the bottom of the S-curve, we guarantee your channel captures massive algorithmic growth."
            },
            {
                "heading": "High-CPM Niche Targeting",
                "text": "Not all views are created equal. We specifically target topics that attract high-paying advertisers (finance, tech, luxury, software). This means you earn significantly more money per 1,000 views compared to standard entertainment channels."
            },
            {
                "heading": "Competitor Gap Analysis",
                "text": "We analyze top competitors in your niche, identify what their audience structure is craving but not receiving, and create content that specifically fills that void, instantly stealing market share."
            }
        ],
        "benefits": ["Predictive Trend Spotting", "High-CPM Targeting", "Competitor Analysis", "Search Volume Optimization"]
    },
    {
        "filename": "service-seo.html",
        "title": "Search Engine Optimization",
        "description": "Advanced YouTube SEO and metadata optimization to dominate search rankings.",
        "html_title": "YouTube SEO Services | NexTube",
        "hero_heading": "Advanced <span class=\"gradient-text\">YouTube SEO</span>",
        "hero_sub": "Dominate search results and capture high-intent viewers.",
        "content_blocks": [
            {
                "heading": "Semantic Search Optimization",
                "text": "YouTube's 2026 SGE (Search Generative Experience) relies heavily on semantic understanding. We optimize your titles, descriptions, and transcripts using NLP (Natural Language Processing) keywords, ensuring the algorithm perfectly understands and recommends your video."
            },
            {
                "heading": "High-Intent Viewer Capture",
                "text": "Browse features are great, but Search drives consistent, evergreen traffic. We optimize for 'How-to' and 'Best of' queries that bring in highly motivated viewers who are ready to watch long-form content, driving up your watch hours."
            },
            {
                "heading": "Metadata Engineering",
                "text": "We craft precise tags, localized subtitles, and highly structured video descriptions with chapters. This gives the YouTube algorithm absolute clarity, resulting in higher rankings on both YouTube and Google Search."
            }
        ],
        "benefits": ["Semantic Keyword Integration", "Evergreen Traffic Generation", "Optimized Video Chapters", "Cross-Platform Ranking"]
    },
    {
        "filename": "service-script-writing.html",
        "title": "Script Writing",
        "description": "Persuasive, psychology-backed scripts crafted by expert writers.",
        "html_title": "YouTube Script Writing | NexTube",
        "hero_heading": "Psychology-Backed <span class=\"gradient-text\">Scripts</span>",
        "hero_sub": "Words that translate directly into watch time and revenue.",
        "content_blocks": [
            {
                "heading": "The 3-Second Hook Architecture",
                "text": "If you lose them in the first 3 seconds, the rest of the video doesn't matter. Our US-native writers specialize in crafting devastatingly effective hooks that instantly grab attention, pose a burning question, and promise massive value."
            },
            {
                "heading": "Open Loop Storytelling",
                "text": "We utilize advanced narrative frameworks like 'Open Loops'. By continuously bringing up new, unresolved questions throughout the script, we create a psychological need for the viewer to keep watching until the very end."
            },
            {
                "heading": "Audience-Specific Pacing",
                "text": "A script for a fast-paced tech review is entirely different from a historic documentary. We tailor the word choice, sentence length, and overall pacing to perfectly match the specific demographic of your niche."
            }
        ],
        "benefits": ["High-Retention Hooks", "Open-Loop Structures", "US-Native Writers", "Niche-Specific Tone"]
    },
    {
        "filename": "service-thumbnail-design.html",
        "title": "Thumbnail Design",
        "description": "Psychologically engineered, high-CTR custom thumbnails that drive clicks.",
        "html_title": "YouTube Thumbnail Design | NexTube",
        "hero_heading": "High-CTR <span class=\"gradient-text\">Thumbnail Design</span>",
        "hero_sub": "The difference between 10,000 and 1,000,000 views.",
        "content_blocks": [
            {
                "heading": "A/B Testing Integration",
                "text": "With YouTube's native 'Test & Compare' feature in 2026, single thumbnails are dead. We design 3 distinct, high-quality thumbnail variations for every video, allowing the algorithm to automatically determine the ultimate winner for maximum CTR."
            },
            {
                "heading": "Psychological Trigger Design",
                "text": "Our designers don't just use bright colors; they use psychology. We incorporate high-contrast elements, exaggerated facial expressions (where applicable), and extreme 'curiosity gaps' that make clicking irresistible."
            },
            {
                "heading": "Mobile-First Legibility",
                "text": "Over 70% of YouTube views come from mobile devices. We design every thumbnail to be perfectly legible and compelling even when scaled down to the size of a postage stamp on a smartphone screen."
            }
        ],
        "benefits": ["3 Variations for A/B Testing", "Curiosity Gap Engineering", "Extreme Contrast Design", "Mobile-Optimized Formatting"]
    },
    {
        "filename": "service-human-voice-over.html",
        "title": "Human Voice Over",
        "description": "Engaging, studio-quality voiceovers from professional voice actors.",
        "html_title": "Human Voice Over Services | NexTube",
        "hero_heading": "Premium <span class=\"gradient-text\">Human Voice Overs</span>",
        "hero_sub": "Build immediate trust, authority, and viewer loyalty.",
        "content_blocks": [
            {
                "heading": "The Authenticity Premium",
                "text": "While AI is advancing, audiences in high-end niches (like finance or premium documentaries) still crave human connection. A real human voice actor naturally injects emotion, subtle pauses, and dynamic intonation that keeps viewers profoundly engaged."
            },
            {
                "heading": "US Market Native Accents",
                "text": "To dominate the high-CPM US market, content must sound local. We exclusively work with professional North American voice actors, completely eliminating language barriers or cultural disconnects."
            },
            {
                "heading": "Studio-Grade Audio Engineering",
                "text": "A great voice needs great engineering. All our voiceovers are processed through professional mixing and mastering chains—removing breath noises, balancing EQ, and applying subtle compression for a warm, broadcast-ready sound."
            }
        ],
        "benefits": ["Deep Emotional Delivery", "Native US Accents", "Broadcast-Ready Audio", "Increased Viewer Trust"]
    },
    {
        "filename": "service-publishing.html",
        "title": "Publishing & Management",
        "description": "Full-scale channel administration including strategic scheduling and analytics.",
        "html_title": "Channel Publishing & Management | NexTube",
        "hero_heading": "Complete <span class=\"gradient-text\">Channel Management</span>",
        "hero_sub": "We handle the backend. You handle the bank account.",
        "content_blocks": [
            {
                "heading": "Data-Backed Publishing Windows",
                "text": "Uploading at the right time matters. We analyze your specific audience's active hours and strategically publish content during peak US timezones, maximizing the initial velocity of your video within the first crucial 2 hours."
            },
            {
                "heading": "Community Cultivation",
                "text": "A subscriber is good; a community member is better. We manage the community tab, pin strategic comments, and use polls to foster a highly engaged audience that consistently returns to your channel."
            },
            {
                "heading": "Algorithmic Pivot Strategies",
                "text": "We monitor your analytics daily. If a specific format or thumbnail style starts underperforming against the 2026 algorithmic baselines, our management team instantly pivots the production strategy, ensuring your channel never stagnates."
            }
        ],
        "benefits": ["Peak-Time Scheduling", "Community Tab Management", "Real-Time Analytics Tracking", "Strategic Pivoting"]
    },
    {
        "filename": "service-ai-voice-over.html",
        "title": "AI Voice Over",
        "description": "Ultra-realistic, premium AI voice generation for rapid content scaling.",
        "html_title": "Premium AI Voice Over | NexTube",
        "hero_heading": "Ultra-Realistic <span class=\"gradient-text\">AI Voice Overs</span>",
        "hero_sub": "Scale your content production instantly without sacrificing quality.",
        "content_blocks": [
            {
                "heading": "The 2026 AI Standard",
                "text": "Forget the robotic voices of the past. We utilize the absolute cutting-edge in generative AI audio. These models feature emotional variance, proper breathing patterns, and hyper-realistic pacing that is virtually indistinguishable from a human."
            },
            {
                "heading": "Rapid Content Scaling",
                "text": "AI voiceovers allow for incredible production speed. If a breaking news topic or viral trend emerges, we can generate a perfectly voiced, broadcast-quality audio track in minutes instead of days, allowing you to be the first to market."
            },
            {
                "heading": "Cost-Effective Consistency",
                "text": "AI voices never get sick, never take days off, and always sound exactly the same. This ensures absolute brand consistency across hundreds of videos while significantly lowering your total production costs compared to hiring top-tier human talent."
            }
        ],
        "benefits": ["Hyper-Realistic Emotion", "Instant Turnaround Time", "Absolute Brand Consistency", "Highly Cost-Effective"]
    }
]

template = """<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description"
        content="{description}">
    <title>{html_title}</title>
    <link rel="stylesheet" href="style.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link
        href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;700;900&display=swap"
        rel="stylesheet">
</head>

<body>
    <div class="cursor-dot" data-cursor-dot></div>
    <div class="cursor-outline" data-cursor-outline></div>

    <header class="header">
        <nav class="navbar container">
            <a href="index.html" class="logo">Nex<span class="gradient-text">Tube</span></a>
            <ul class="nav-links">
                <li class="nav-item-dropdown">
                    <a href="index.html#services">Services ▾</a>
                    <ul class="dropdown">
                        <li><a href="service-automation.html">YouTube Channel Automation</a></li>
                        <li><a href="service-video-production.html">Video Production</a></li>
                        <li><a href="service-topic-research.html">Topic Research</a></li>
                        <li><a href="service-seo.html">Search Engine Optimization</a></li>
                        <li><a href="service-script-writing.html">Script Writing</a></li>
                        <li><a href="service-thumbnail-design.html">Thumbnail Design</a></li>
                        <li><a href="service-human-voice-over.html">Human Voice Over</a></li>
                        <li><a href="service-publishing.html">Publishing & Management</a></li>
                        <li><a href="service-ai-voice-over.html">AI Voice Over</a></li>
                    </ul>
                </li>
                <li><a href="index.html#benefits">Benefits</a></li>
                <li><a href="index.html#testimonials">Reviews</a></li>
                <li><a href="index.html#faq">FAQ</a></li>
                <li><a href="blog.html">Blog</a></li>
            </ul>
            <a href="index.html#contact" class="btn btn-primary">Get Started</a>
            <div class="hamburger">
                <div class="line"></div>
                <div class="line"></div>
                <div class="line"></div>
            </div>
        </nav>
    </header>

    <main>
        <!-- Service Hero Section -->
        <section class="hero section" style="padding-top: 150px; min-height: 50vh; display: flex; align-items: center;">
            <div class="container hero-content" style="flex-direction: column; text-align: center; justify-content: center;">
                <div class="hero-text reveal" style="max-width: 800px; margin: 0 auto;">
                    <h1 class="hero-title">{hero_heading}</h1>
                    <p class="hero-subtitle">{hero_sub}</p>
                </div>
            </div>
        </section>

        <!-- Service Content Section -->
        <section class="section" style="padding-top: 0;">
            <div class="container">
                <div style="display: grid; grid-template-columns: 1fr; gap: 3rem; margin-bottom: 4rem;">
                    {content_blocks_html}
                </div>

                <div class="glass-card premium-card reveal" style="padding: 3rem;">
                    <h3 style="margin-bottom: 1.5rem; font-size: 1.8rem; color: var(--text-primary);">Service Benefits</h3>
                    <ul class="benefits-list" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem;">
                        {benefits_html}
                    </ul>
                </div>
            </div>
        </section>

        <!-- CTA Section -->
        <section id="contact" class="cta-section section">
            <div class="container">
                <div class="cta-box glass-card reveal">
                    <h2>Ready to Build Your <span class="gradient-text">Cash Cow</span> Empire?</h2>
                    <p>Spots are limited. Apply now for a free channel audit and strategy session.</p>
                    <form class="cta-form">
                        <input type="email" placeholder="Enter your email address" required>
                        <button type="submit" class="btn btn-primary">Claim My Free Strategy Call</button>
                    </form>
                </div>
            </div>
        </section>
    </main>

    <footer class="footer">
        <div class="container footer-content">
            <div class="footer-brand">
                <a href="index.html" class="logo">Nex<span class="gradient-text">Tube</span></a>
                <p>The premier YouTube Automation agency delivering guaranteed results for investors and creators.</p>
                <div class="socials">
                    <a href="#">TW</a>
                    <a href="#">IG</a>
                    <a href="#">YT</a>
                </div>
            </div>
            <div class="footer-links">
                <div class="link-group">
                    <h4>Company</h4>
                    <a href="#">About Us</a>
                    <a href="#">Careers</a>
                    <a href="#">Contact</a>
                </div>
                <div class="link-group">
                    <h4>Services</h4>
                    <a href="#">Faceless Channels</a>
                    <a href="#">Personal Brands</a>
                    <a href="#">Shorts Agency</a>
                </div>
                <div class="link-group">
                    <h4>Legal</h4>
                    <a href="#">Privacy Policy</a>
                    <a href="#">Terms of Service</a>
                </div>
            </div>
        </div>
        <div class="footer-bottom">
            <p>&copy; 2026 NexTube Automation. All rights reserved.</p>
        </div>
    </footer>

    <script src="script.js"></script>
</body>

</html>
"""

for service in services:
    content_html = ""
    for i, block in enumerate(service['content_blocks']):
        delay = i * 1
        content_html += f"""
                    <div class="glass-card reveal delay-{delay}" style="padding: 2.5rem;">
                        <h3 style="margin-bottom: 1rem; color: var(--accent-1); font-size: 1.5rem;">{block['heading']}</h3>
                        <p style="color: var(--text-secondary); line-height: 1.8;">{block['text']}</p>
                    </div>"""
    
    benefits_html = ""
    for benefit in service['benefits']:
        benefits_html += f"""
                        <li style="display: flex; align-items: center; gap: 10px;">
                            <div class="icon-check" style="width: 24px; height: 24px; font-size: 12px;">✓</div>
                            <span style="color: var(--text-primary); font-weight: 500;">{benefit}</span>
                        </li>"""

    final_html = template.format(
        description=service['description'],
        html_title=service['html_title'],
        hero_heading=service['hero_heading'],
        hero_sub=service['hero_sub'],
        content_blocks_html=content_html,
        benefits_html=benefits_html
    )

    with open(service["filename"], "w", encoding="utf-8") as f:
        f.write(final_html)

print("Successfully generated all 9 service pages.")
