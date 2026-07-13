from typing import Dict, List
from backend.models import RiskLevel, PPECompliance


class RiskAnalyzer:
    @staticmethod
    def analyze_risk(compliance: PPECompliance) -> Dict:
        missing_items = []
        if not compliance.helmet:
            missing_items.append("helmet")
        if not compliance.vest:
            missing_items.append("vest")
        if not compliance.mask:
            missing_items.append("mask")
        if not compliance.gloves:
            missing_items.append("gloves")
        if not compliance.goggles:
            missing_items.append("goggles")
        
        risk_level = RiskAnalyzer._determine_risk_level(len(missing_items))
        
        explanation = RiskAnalyzer._generate_explanation(missing_items, risk_level)
        recommendations = RiskAnalyzer._generate_recommendations(missing_items, risk_level)
        
        return {
            "risk_level": risk_level,
            "missing_items": missing_items,
            "explanation": explanation,
            "recommendations": recommendations
        }

    @staticmethod
    def _determine_risk_level(missing_count: int) -> RiskLevel:
        if missing_count == 0:
            return RiskLevel.LOW
        elif missing_count == 1:
            return RiskLevel.MEDIUM
        elif missing_count == 2:
            return RiskLevel.HIGH
        else:
            return RiskLevel.CRITICAL

    @staticmethod
    def _generate_explanation(missing_items: List[str], risk_level: RiskLevel) -> str:
        if not missing_items:
            return "All PPE items present - Worker is fully protected"
        
        if risk_level == RiskLevel.MEDIUM:
            return f"Missing {missing_items[0]} - Moderate risk to worker safety"
        elif risk_level == RiskLevel.HIGH:
            return f"Missing {', '.join(missing_items)} - High risk to worker safety"
        elif risk_level == RiskLevel.CRITICAL:
            return f"Multiple PPE missing ({', '.join(missing_items)}) - Critical safety violation"
        
        return "Unknown risk"

    @staticmethod
    def _generate_recommendations(missing_items: List[str], risk_level: RiskLevel) -> List[str]:
        recommendations = []
        
        for item in missing_items:
            recommendations.append(f"Provide {item} immediately")
        
        if risk_level == RiskLevel.CRITICAL:
            recommendations.append("RESTRICT ACCESS - Supervisor inspection required")
            recommendations.append("Document safety violation")
        elif risk_level == RiskLevel.HIGH:
            recommendations.append("Supervisor attention required")
            recommendations.append("Monitor worker closely")
        elif risk_level == RiskLevel.MEDIUM:
            recommendations.append("Monitor worker compliance")
            recommendations.append("Provide safety training if needed")
        
        return recommendations
