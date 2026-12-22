# Dataset Analysis Toolset for ML Readiness
# Analyzes datasets for safety, bias, outliers, and quality

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
import pandas as pd
import numpy as np
from io import StringIO
import json
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

class DatasetAnalysisRequest(BaseModel):
    """Request model for comprehensive dataset analysis"""
    dataset: str = Field(..., description="Raw dataset as CSV/JSON string")
    analysis_type: str = Field(default="full", description="'full', 'bias', 'outliers', 'quality'")
    target_column: Optional[str] = Field(None, description="Target column name")
    sensitive_columns: Optional[List[str]] = Field(default_factory=list, description="Columns for bias check")

class DatasetAnalysisResponse(BaseModel):
    """Structured response for dataset analysis"""
    is_ml_safe: bool
    safety_score: float
    summary: dict
    issues: list[str]
    recommendations: list[str]
    status: str = "success"

class DatasetToolset:
    """ML Dataset Analysis Toolset - Checks safety, bias, outliers for ML readiness"""

    def __init__(self):
        """Initialize analyzer with optimized settings"""
        pass

    def _load_data(self, dataset: str) -> pd.DataFrame:
        """Load CSV/JSON dataset safely"""
        try:
            if dataset.strip().startswith('[') or '{' in dataset[:100]:
                data = json.loads(dataset)
                return pd.DataFrame(data)
            else:
                return pd.read_csv(StringIO(dataset), nrows=5000)
        except:
            return pd.DataFrame()

    def _quality_check(self, df: pd.DataFrame) -> dict:
        """Fast data quality assessment"""
        if df.empty:
            return {"error": "Cannot load dataset"}
        
        missing_pct = df.isnull().sum().mean() / len(df) * 100
        dups = int(df.duplicated().sum())
        
        return {
            "rows": len(df),
            "cols": len(df.columns),
            "missing_pct": round(float(missing_pct), 1),
            "duplicates": dups,
            "memory_mb": round(df.memory_usage(deep=True).sum() / 1024**2, 1)
        }

    def _outlier_check(self, df: pd.DataFrame) -> dict:
        """Detect outliers in numeric columns"""
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        outliers = {}
        
        for col in numeric_cols[:5]:  # Limit for speed
            Q1, Q3 = df[col].quantile([0.25, 0.75])
            IQR = Q3 - Q1
            outliers[col] = {
                "pct": round(len(df[(df[col] < Q1-1.5*IQR) | (df[col] > Q3+1.5*IQR)])/len(df)*100, 1)
            }
        
        high_outliers = [col for col, info in outliers.items() if info["pct"] > 10]
        return {
            "high_outlier_cols": high_outliers,
            "avg_outlier_pct": round(sum(info["pct"] for info in outliers.values()) / max(len(outliers), 1), 1)
        }

    def _bias_check(self, df: pd.DataFrame, sensitive_cols: list, target_col: str = None) -> dict:
        """Check for bias in sensitive attributes"""
        bias_issues = []
        auto_sensitive = [col for col in df.columns 
                         if any(x in col.lower() for x in ['gender', 'race', 'age', 'sex'])]
        sensitive_cols = sensitive_cols or auto_sensitive
        
        for col in sensitive_cols:
            if col in df.columns:
                dist = df[col].value_counts(normalize=True).head()
                if len(dist) > 1:
                    imbalance = dist.iloc[0] / dist.iloc[-1]
                    if imbalance > 3:
                        bias_issues.append(f"{col}: {imbalance:.1f}x imbalance")
        
        return {"bias_issues": bias_issues, "has_bias": len(bias_issues) > 0}

    async def analyze_dataset(
        self, 
        dataset: str,
        analysis_type: str = "full",
        target_column: Optional[str] = None,
        sensitive_columns: Optional[list] = None
    ) -> str:
        """
        🚀 Comprehensive ML Dataset Analysis
        
        Analyzes raw datasets for ML readiness by checking:
        - Data quality (missing values, duplicates)
        - Outliers that affect model training  
        - Bias in sensitive attributes (gender, race, age)
        - Overall ML safety score (0-100)
        
        Args:
            dataset: CSV or JSON string (e.g. "name,age,salary\nJohn,30,50000")
            analysis_type: "full" | "quality" | "outliers" | "bias" 
            target_column: Name of target/prediction column
            sensitive_columns: ["gender", "race"] for bias analysis
            
        Returns:
            JSON analysis report with safety score and recommendations
        """
        try:
            df = self._load_data(dataset)
            if df.empty:
                return json.dumps({
                    "error": "Failed to parse dataset. Use CSV format: 'col1,col2\\nval1,val2'"
                })
            
            # Run all checks
            quality = self._quality_check(df)
            outliers = self._outlier_check(df)
            bias = self._bias_check(df, sensitive_columns, target_column)
            
            # Calculate safety score
            score = 100
            if quality["missing_pct"] > 10: score -= 30
            elif quality["missing_pct"] > 5: score -= 15
            if outliers["avg_outlier_pct"] > 10: score -= 25
            if bias["has_bias"]: score -= 20
            if quality["duplicates"] / quality["rows"] > 0.05: score -= 15
            
            is_safe = score >= 70
            
            # Issues & recommendations
            issues = []
            recs = []
            
            if quality["missing_pct"] > 5:
                issues.append(f"Missing data: {quality['missing_pct']}%")
                recs.append("✅ Impute or drop missing values")
            if outliers["high_outlier_cols"]:
                issues.append(f"Outliers: {outliers['high_outlier_cols']}")
                recs.append("✅ Clip/winsorize outliers")
            if bias["has_bias"]:
                issues.append(f"Bias: {bias['bias_issues'][:2]}")
                recs.append("✅ Balance sensitive attributes")
            
            response = DatasetAnalysisResponse(
                is_ml_safe=is_safe,
                safety_score=round(float(score), 1),
                summary=quality,
                issues=issues,
                recommendations=recs
            )
            
            return response.model_dump_json(indent=2)
            
        except Exception as e:
            return json.dumps({
                "error": f"Analysis failed: {str(e)}",
                "status": "error"
            })

    def get_tools(self) -> dict[str, Any]:
        """Available tools for OpenAI function calling"""
        return {
            'analyze_dataset': self,
        }