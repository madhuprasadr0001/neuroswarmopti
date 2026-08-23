from pathlib import Path
import pandas as pd
import joblib
import numpy as np
from stable_baselines3 import PPO

from optimizer.pso import optimize as pso_optimize
from ml.snn_detector import SpikeDetector


class CloudIntelligence:

    def __init__(
        self,
        forecaster_path="models/workload_forecaster.joblib",
        anomaly_path="models/isolation_forest.joblib",
        ppo_path="models/queen_ppo",
    ):

        # --------------------------------------------------
        # Load trained models
        # --------------------------------------------------

        self.forecaster_bundle = joblib.load(
            forecaster_path
        )

        self.anomaly_bundle = joblib.load(
            anomaly_path
        )

        self.forecaster = (
            self.forecaster_bundle["model"]
        )

        self.forecaster_features = (
            self.forecaster_bundle["features"]
        )

        self.anomaly_model = (
            self.anomaly_bundle["model"]
        )

        self.anomaly_features = (
            self.anomaly_bundle["features"]
        )

        # --------------------------------------------------
        # SNN
        # --------------------------------------------------

        self.spike_detector = SpikeDetector()

        # --------------------------------------------------
        # PPO Queen
        # --------------------------------------------------

        self.queen = PPO.load(
            ppo_path
        )

        # --------------------------------------------------
        # Action mapping
        # --------------------------------------------------

        self.action_names = {
            0: "HOLD",
            1: "SCALE_UP",
            2: "SCALE_DOWN",
            3: "RESIZE_DOWN",
        }

    # ======================================================
    # FORECAST
    # ======================================================

    def forecast(self, telemetry):

        values = {
            feature: [
                telemetry[feature]
            ]
            for feature in self.forecaster_features
        }

        X = pd.DataFrame(
            values,
            columns=self.forecaster_features
        )

        prediction = float(
            self.forecaster.predict(X)[0]
        )

        return prediction
    # ======================================================
    # ANOMALY DETECTION
    # ======================================================

    def anomaly(self, telemetry):

        X = pd.DataFrame(
            [{
                feature: telemetry[feature]
                for feature in self.anomaly_features
            }],
            columns=self.anomaly_features,
        )

        prediction = int(
            self.anomaly_model.predict(X)[0]
        )

        is_anomaly = prediction == -1

        score = float(
            -self.anomaly_model.decision_function(X)[0]
        )

        return {
            "is_anomaly": is_anomaly,
            "score": score,
        }

    # ======================================================
    # SNN
    # ======================================================

    def spike_detection(
        self,
        cpu_history,
    ):

        score = self.spike_detector.score(
            cpu_history
        )

        explanation = (
            self.spike_detector.explain(
                score
            )
        )

        return {
            "score": float(score),
            "explanation": explanation,
        }

    # ======================================================
    # PSO
    # ======================================================

    def optimize(
        self,
        telemetry,
        predicted_cpu,
    ):

        current = {
            "replicas": int(
                telemetry.get(
                    "replicas",
                    8
                )
            )
        }

        result = pso_optimize(
            current=current,
            predicted_cpu=predicted_cpu,
            predicted_memory=float(
                telemetry["memory_usage"]
            ),
            predicted_latency=float(
                telemetry["latency_ms"]
            ),
            target_sla=float(
                telemetry.get(
                    "target_sla_ms",
                    250
                )
            ),
        )

        return result

    # ======================================================
    # PPO QUEEN
    # ======================================================

    def queen_decision(
    self,
    telemetry,
    predicted_cpu,
    ):

        cpu = float(
            telemetry["cpu_usage"]
        )

        memory = float(
            telemetry["memory_usage"]
        )

        request_rate = float(
            telemetry["request_rate"]
        )

        latency = float(
            telemetry["latency_ms"]
        )

        latency_normalized = np.clip(
            latency / 500.0,
            0.0,
            1.0,
        )

        request_normalized = np.clip(
            request_rate / 1000.0,
            0.0,
            1.0,
        )

        predicted_normalized = np.clip(
            predicted_cpu,
            0.0,
            1.0,
        )

        cost = np.clip(
            float(
                telemetry.get(
                    "cost_normalized",
                    0.5,
                )
            ),
            0.0,
            1.0,
        )

        sla_margin = np.clip(
            1.0 - latency_normalized,
            0.0,
            1.0,
        )

        observation = np.array(
            [
                cpu,
                memory,
                request_normalized,
                latency_normalized,
                cost,
                predicted_normalized,
                sla_margin,
            ],
            dtype=np.float32,
        )

        action, _ = self.queen.predict(
            observation,
            deterministic=True,
        )

        action = int(action)

        return {
            "action": action,
            "action_name": self.action_names[action],
        }

    # ======================================================
    # COMPLETE ANALYSIS
    # ======================================================

    def analyze(
        self,
        telemetry,
        cpu_history=None,
    ):

        if cpu_history is None:

            cpu_history = [
                telemetry["cpu_usage"]
            ]

        # --------------------------------------------------
        # 1. Forecast
        # --------------------------------------------------

        predicted_cpu = self.forecast(
            telemetry
        )

        # --------------------------------------------------
        # 2. Anomaly
        # --------------------------------------------------

        anomaly = self.anomaly(
            telemetry
        )

        # --------------------------------------------------
        # 3. SNN
        # --------------------------------------------------

        spike = self.spike_detection(
            cpu_history
        )

        # --------------------------------------------------
        # 4. PSO
        # --------------------------------------------------

        optimization = self.optimize(
            telemetry,
            predicted_cpu,
        )

        # --------------------------------------------------
        # 5. PPO
        # --------------------------------------------------

        queen = self.queen_decision(
            telemetry,
            predicted_cpu,
        )

        # --------------------------------------------------
        # 6. Safety gate
        # --------------------------------------------------

        safety = self._safety_gate(
            telemetry=telemetry,
            predicted_cpu=predicted_cpu,
            anomaly=anomaly,
            spike=spike,
            optimization=optimization,
            queen=queen,
        )

        # --------------------------------------------------
        # Final decision
        # --------------------------------------------------

        if safety["approved"]:

            final_decision = (
                optimization["recommendation"]
            )

        else:

            final_decision = "HOLD"

        return {

            "telemetry": telemetry,

            "forecast": {
                "predicted_cpu": predicted_cpu,
                "horizon_minutes": 5,
            },

            "anomaly": anomaly,

            "snn": spike,

            "optimization": optimization,

            "queen": queen,

            "safety": safety,

            "decision": final_decision,

            "explainability": (
                self._build_explanation(
                    telemetry,
                    predicted_cpu,
                    anomaly,
                    spike,
                    optimization,
                    queen,
                    safety,
                    final_decision,
                )
            ),
        }

    # ======================================================
    # SAFETY GATE
    # ======================================================

    def _safety_gate(
        self,
        telemetry,
        predicted_cpu,
        anomaly,
        spike,
        optimization,
        queen,
    ):

        reasons = []

        approved = True

        latency = float(
            telemetry["latency_ms"]
        )

        target_sla = float(
            telemetry.get(
                "target_sla_ms",
                250
            )
        )

        # --------------------------------------------------
        # SLA protection
        # --------------------------------------------------

        if latency > target_sla:

            approved = False

            reasons.append(
                "Current latency exceeds SLA target."
            )

        # --------------------------------------------------
        # Predicted overload
        # --------------------------------------------------

        if predicted_cpu > 0.90:

            approved = False

            reasons.append(
                "Predicted CPU is above the safe threshold."
            )

        # --------------------------------------------------
        # Anomaly protection
        # --------------------------------------------------

        if anomaly["is_anomaly"]:

            approved = False

            reasons.append(
                "Isolation Forest detected anomalous telemetry."
            )

        # --------------------------------------------------
        # Spike protection
        # --------------------------------------------------

        if spike["score"] > 0.80:

            approved = False

            reasons.append(
                "Spike detector indicates sudden workload change."
            )

        # --------------------------------------------------
        # Scaling-down protection
        # --------------------------------------------------

        if (
            optimization["recommendation"]
            == "SCALE_DOWN"
            and predicted_cpu > 0.75
        ):

            approved = False

            reasons.append(
                "Scale-down rejected because predicted CPU is high."
            )

        if approved:

            reasons.append(
                "All safety checks passed."
            )

        return {
            "approved": approved,
            "reasons": reasons,
        }

    # ======================================================
    # EXPLAINABILITY
    # ======================================================

    def _build_explanation(
        self,
        telemetry,
        predicted_cpu,
        anomaly,
        spike,
        optimization,
        queen,
        safety,
        final_decision,
    ):

        return {

            "decision": final_decision,

            "why": (
                f"The platform recommends "
                f"{final_decision} after evaluating "
                f"predicted workload, resource "
                f"utilization, anomalies, latency, "
                f"SLA constraints and optimization cost."
            ),

            "forecast_evidence": (
                f"Predicted CPU utilization: "
                f"{predicted_cpu:.2%}"
            ),

            "anomaly_evidence": (
                "Anomaly detected."
                if anomaly["is_anomaly"]
                else "Telemetry appears normal."
            ),

            "spike_evidence": (
                f"Spike score: "
                f"{spike['score']:.3f}"
            ),

            "optimization_evidence": (
                f"PSO recommends "
                f"{optimization['recommended_replicas']} "
                f"replicas instead of "
                f"{optimization['current_replicas']}."
            ),

            "cost_evidence": (
                f"Estimated optimization saving: "
                f"{optimization['estimated_saving_percent']:.2f}%."
            ),

            "queen_evidence": (
                f"PPO Queen action: "
                f"{queen['action_name']}."
            ),

            "safety_evidence": safety["reasons"],
        }