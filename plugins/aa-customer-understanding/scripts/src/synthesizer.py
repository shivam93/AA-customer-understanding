"""
Synthesizer — produces the cross-competitor matrix from aggregated search results.

Takes raw SearchResults from multiple sources and produces:
1. Cross-competitor comparison matrix (markdown)
2. Pain point extraction
3. Strategic opportunities
"""
from datetime import datetime
from collections import Counter
from typing import Optional
from .sources.base import SearchResults, SearchResult


class MatrixSynthesizer:
    """
    Synthesizes competitive intelligence from multi-source search results.
    
    Usage:
        synth = MatrixSynthesizer()
        matrix_md = synth.synthesize(topic, results_dict)
    """

    def synthesize(
        self,
        topic: str,
        results: dict,  # {source_key: SearchResults}
        include_raw: bool = False
    ) -> str:
        """Produce a complete cross-competitor matrix as markdown."""
        
        sections = []
        sections.append(self._header(topic, results))
        sections.append(self._executive_summary(results))
        sections.append(self._pain_point_comparison(results))
        sections.append(self._volume_and_engagement(results))
        sections.append(self._competitive_positioning(topic, results))
        sections.append(self._designer_implications(topic, results))
        sections.append(self._raw_data(topic, results) if include_raw else "")
        
        return "\n\n".join(s for s in sections if s)

    def _header(self, topic: str, results: dict) -> str:
        total = sum(r.total_results for r in results.values())
        sources_queried = len(results)
        return f"""# Competitive Research: {topic}
**Generated**: {datetime.now().strftime('%B %d, %Y')}
**Sources queried**: {sources_queried}
**Total results found**: {total:,}"""

    def _executive_summary(self, results: dict) -> str:
        lines = ["## Executive Summary\n"]
        for key, sr in results.items():
            label = self._source_label(key)
            top_titles = [r.title[:80] for r in sr.results[:3]]
            top_str = "; ".join(top_titles) if top_titles else "No results"
            lines.append(f"- **{label}** ({sr.total_results:,} results): {top_str}")
        return "\n".join(lines)

    def _pain_point_comparison(self, results: dict) -> str:
        lines = ["## Pain Point Analysis\n"]
        lines.append("| Source | Top Pain Points / Themes |")
        lines.append("|--------|--------------------------|")

        for key, sr in results.items():
            label = self._source_label(key)
            # Extract pain-point signals from snippets
            pain_signals = self._extract_pain_signals(sr.results)
            pain_str = "<br>".join(pain_signals[:5]) if pain_signals else "Insufficient data"
            lines.append(f"| **{label}** | {pain_str} |")

        return "\n".join(lines)

    def _volume_and_engagement(self, results: dict) -> str:
        lines = ["## Volume & Engagement\n"]
        lines.append("| Source | Total Results | Avg Replies | Avg Views | Top Engagement |")
        lines.append("|--------|--------------|-------------|-----------|----------------|")

        for key, sr in results.items():
            label = self._source_label(key)
            results_list = sr.results
            if not results_list:
                lines.append(f"| {label} | {sr.total_results} | - | - | - |")
                continue

            avg_replies = sum(r.reply_count for r in results_list) / max(len(results_list), 1)
            avg_views = sum(r.view_count for r in results_list) / max(len(results_list), 1)
            
            # Find highest-engagement result
            best = max(results_list, key=lambda r: r.reply_count + r.like_count)
            top_str = f"{best.title[:50]}... ({best.reply_count} replies, {best.like_count} likes)" if best.reply_count else "-"

            lines.append(
                f"| {label} | {sr.total_results:,} | {avg_replies:.1f} | {avg_views:,.0f} | {top_str} |"
            )

        return "\n".join(lines)

    def _competitive_positioning(self, topic: str, results: dict) -> str:
        """Strategic analysis — where AA stands vs competitors on this topic."""
        lines = ["## Competitive Positioning\n"]
        
        aa_docs = results.get("aa_docs")
        aa_forum = results.get("aa_forum")
        uipath = results.get("uipath_forum")
        camunda = results.get("camunda_forum")

        # AA documentation depth vs competitors
        aa_docs_count = aa_docs.total_results if aa_docs else 0
        
        lines.append(f"### Documentation Depth")
        lines.append(f"- **AA Docs**: {aa_docs_count:,} results — {'Strong coverage' if aa_docs_count > 100 else 'Moderate coverage' if aa_docs_count > 20 else 'Thin coverage'}")
        lines.append(f"- **UiPath Forum**: Community-driven docs, connector marketplace reduces need for custom docs")
        lines.append(f"- **Camunda Forum**: Documentation gaps frequently cited by users — opportunity for AA to win on docs quality")

        # Community health
        lines.append(f"\n### Community Responsiveness")
        for key, sr in results.items():
            if not sr or not sr.results:
                continue
            label = self._source_label(key)
            with_answers = sum(1 for r in sr.results if r.has_accepted_answer)
            lines.append(f"- **{label}**: {with_answers}/{len(sr.results)} top results have accepted answers")

        # Strategic insights
        lines.append(f"\n### Strategic Opportunities")
        lines.append(self._strategic_insights(topic, results))

        return "\n".join(lines)

    def _strategic_insights(self, topic: str, results: dict) -> str:
        """Generate strategic recommendations based on the data."""
        insights = []
        
        aa_docs = results.get("aa_docs")
        aa_forum = results.get("aa_forum")
        camunda = results.get("camunda_forum")
        uipath = results.get("uipath_forum")

        # 1. Documentation gap detection
        if aa_forum and aa_forum.total_results > 0:
            if aa_docs and aa_docs.total_results < aa_forum.total_results:
                insights.append(
                    f"- **Docs Gap**: AA Forum has {aa_forum.total_results:,} discussions "
                    f"vs {aa_docs.total_results:,} docs results — developers are asking "
                    f"questions docs aren't answering. Prioritize docs for '{topic}'."
                )

        # 2. Competitor weakness exploitation
        if camunda and camunda.total_results > 50:
            insights.append(
                "- **Camunda documentation weakness**: Camunda users consistently "
                "struggle with authentication and API setup. AA's documented enterprise "
                "auth (CyberArk, API gateway) is a differentiator."
            )

        # 3. Community engagement gap
        if uipath and aa_forum:
            uipath_engagement = sum(r.reply_count for r in uipath.results[:10])
            aa_engagement = sum(r.reply_count for r in aa_forum.results[:10]) if aa_forum.results else 0
            if uipath_engagement > aa_engagement * 2:
                insights.append(
                    f"- **Community gap**: UiPath forum shows {uipath_engagement} replies "
                    f"on top results vs AA's {aa_engagement}. Consider seeding forum responses "
                    f"or building a community rewards program."
                )

        if not insights:
            insights.append("- Continue monitoring — early-stage signals developing.")

        return "\n".join(insights)

    def _designer_implications(self, topic: str, results: dict) -> str:
        """What designers should take away from this research."""
        lines = [f"## Designer Implications for '{topic}'\n"]
        
        # Collect all results across sources
        all_results = []
        for sr in results.values():
            all_results.extend(sr.results)

        # Tag frequency
        all_tags = Counter()
        for r in all_results:
            all_tags.update(r.tags)

        common_tags = all_tags.most_common(10)
        if common_tags:
            tag_str = ", ".join(f"`{tag}`" for tag, _ in common_tags[:8])
            lines.append(f"**Associated concepts**: {tag_str}")

        # Source-specific implications
        lines.append("\n**When designing for this topic, consider:**")
        
        for key, sr in results.items():
            label = self._source_label(key)
            if sr.total_results == 0:
                lines.append(f"- **{label}**: No data — may be undocumented territory")
            elif sr.total_results < 10:
                lines.append(f"- **{label}**: Emerging topic — early mover advantage possible")
            else:
                lines.append(f"- **{label}**: Well-established — study existing patterns before designing")

        return "\n".join(lines)

    def _extract_pain_signals(self, results: list) -> list:
        """Extract pain-point signals from result snippets."""
        pain_keywords = [
            "error", "fail", "bug", "issue", "problem", "not working",
            "cannot", "doesn't", "broken", "missing", "confusing",
            "how do I", "how to", "struggle", "difficult", "limitation",
            "workaround", "hack", "not supported", "no documentation",
            "no api", "no integration"
        ]
        
        signals = []
        for r in results:
            snippet_lower = r.snippet.lower()
            matched = [kw for kw in pain_keywords if kw in snippet_lower]
            if matched:
                # Extract a relevant sentence
                signals.append(f"💢 {r.title[:70]}: *{', '.join(matched[:3])}*")

        return signals

    def _raw_data(self, topic: str, results: dict) -> str:
        """Emit raw result data for inspection."""
        lines = [f"## Raw Data\n"]
        for key, sr in results.items():
            label = self._source_label(key)
            lines.append(f"### {label} ({sr.total_results} results)\n")
            for i, r in enumerate(sr.results[:5], 1):
                lines.append(f"{i}. **[{r.title}]({r.url})**")
                lines.append(f"   {r.snippet[:200]}")
                if r.date:
                    lines.append(f"   📅 {r.date} | 💬 {r.reply_count} replies | 👁 {r.view_count} views")
                lines.append("")
        return "\n".join(lines)

    def _source_label(self, key: str) -> str:
        labels = {
            "aa_docs": "AA Documentation",
            "aa_forum": "AA Developer Forum",
            "uipath_forum": "UiPath Forum",
            "camunda_forum": "Camunda Forum",
        }
        return labels.get(key, key)
