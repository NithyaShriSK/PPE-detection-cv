from typing import List, Dict
from backend.models import PPECompliance, SafetyStatus, RiskLevel


class ComplianceCalculator:
    @staticmethod
    def calculate_score(compliance: PPECompliance) -> int:
        score = 0
        if compliance.helmet:
            score += 20
        if compliance.vest:
            score += 20
        if compliance.mask:
            score += 20
        if compliance.gloves:
            score += 20
        if compliance.goggles:
            score += 20
        return score

    @staticmethod
    def determine_safety_status(score: int) -> SafetyStatus:
        if score > 90:
            return SafetyStatus.SAFE
        elif score >= 70:
            return SafetyStatus.WARNING
        else:
            return SafetyStatus.UNSAFE

    @staticmethod
    def determine_risk_level(compliance: PPECompliance) -> RiskLevel:
        missing_count = 0
        if not compliance.helmet:
            missing_count += 1
        if not compliance.vest:
            missing_count += 1
        if not compliance.mask:
            missing_count += 1
        if not compliance.gloves:
            missing_count += 1
        if not compliance.goggles:
            missing_count += 1
        
        if missing_count == 0:
            return RiskLevel.LOW
        elif missing_count == 1:
            return RiskLevel.MEDIUM
        elif missing_count == 2:
            return RiskLevel.HIGH
        else:
            return RiskLevel.CRITICAL

    @staticmethod
    def generate_recommendations(compliance: PPECompliance, risk_level: RiskLevel) -> List[str]:
        recommendations = []
        
        if not compliance.helmet:
            recommendations.append("Provide safety helmet immediately")
        if not compliance.vest:
            recommendations.append("Issue high-visibility safety vest")
        if not compliance.mask:
            recommendations.append("Ensure face mask is worn")
        if not compliance.gloves:
            recommendations.append("Provide safety gloves")
        if not compliance.goggles:
            recommendations.append("Require safety goggles")
        
        if risk_level == RiskLevel.CRITICAL:
            recommendations.append("RESTRICT ACCESS - Supervisor inspection required")
        elif risk_level == RiskLevel.HIGH:
            recommendations.append("Supervisor attention required")
        elif risk_level == RiskLevel.MEDIUM:
            recommendations.append("Monitor worker compliance")
        
        return recommendations

    @staticmethod
    def get_missing_ppe(compliance: PPECompliance) -> List[str]:
        missing = []
        if not compliance.helmet:
            missing.append("helmet")
        if not compliance.vest:
            missing.append("vest")
        if not compliance.mask:
            missing.append("mask")
        if not compliance.gloves:
            missing.append("gloves")
        if not compliance.goggles:
            missing.append("goggles")
        return missing
