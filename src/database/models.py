"""SQLAlchemy 2.x typed relational and temporal data model."""

from __future__ import annotations

from sqlalchemy import JSON, Boolean, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Declarative base for all relational projection tables."""


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    timezone: Mapped[str] = mapped_column(String(64), default="Asia/Tehran")
    sex: Mapped[str | None] = mapped_column(String(16))
    birth_year: Mapped[int | None] = mapped_column(Integer)
    age_years: Mapped[int | None] = mapped_column(Integer)
    height_cm: Mapped[float | None] = mapped_column(Float)
    updated_at: Mapped[str] = mapped_column(String(64))


class ConsultationSession(Base):
    __tablename__ = "consultation_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    started_at: Mapped[str] = mapped_column(String(64))
    summary: Mapped[str | None] = mapped_column(Text)


class ProfileObservation(Base):
    __tablename__ = "profile_observations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    category: Mapped[str] = mapped_column(String(64), index=True)
    attribute: Mapped[str] = mapped_column(String(64), index=True)
    value_json: Mapped[dict] = mapped_column(JSON)
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    recorded_at: Mapped[str] = mapped_column(String(64))
    source: Mapped[str] = mapped_column(String(32))
    verification_status: Mapped[str] = mapped_column(String(32))
    confidence: Mapped[str] = mapped_column(String(16))
    supersedes_id: Mapped[str | None] = mapped_column(String(64))
    is_superseded: Mapped[bool] = mapped_column(Boolean, default=False)


class NutritionPlan(Base):
    __tablename__ = "nutrition_plans"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    name: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[str] = mapped_column(String(64))


class NutritionPlanVersion(Base):
    __tablename__ = "nutrition_plan_versions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    plan_id: Mapped[str] = mapped_column(ForeignKey("nutrition_plans.id"), index=True)
    version_number: Mapped[int] = mapped_column(Integer)
    effective_from: Mapped[str] = mapped_column(String(64), index=True)
    effective_until: Mapped[str | None] = mapped_column(String(64), index=True)
    daily_calories_kcal: Mapped[float] = mapped_column(Float)
    protein_g: Mapped[float] = mapped_column(Float)
    fat_g: Mapped[float] = mapped_column(Float)
    carbs_g: Mapped[float] = mapped_column(Float)
    fiber_g: Mapped[float | None] = mapped_column(Float)
    replaces_version_id: Mapped[str | None] = mapped_column(ForeignKey("nutrition_plan_versions.id"))
    change_reason: Mapped[str | None] = mapped_column(Text)


class FastingProtocol(Base):
    __tablename__ = "fasting_protocols"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    version_number: Mapped[int] = mapped_column(Integer, default=1)
    protocol_name: Mapped[str] = mapped_column(String(64))
    fasting_hours: Mapped[float] = mapped_column(Float)
    eating_hours: Mapped[float] = mapped_column(Float)
    eating_window_start: Mapped[str | None] = mapped_column(String(16))
    eating_window_end: Mapped[str | None] = mapped_column(String(16))
    effective_from: Mapped[str] = mapped_column(String(64), index=True)
    effective_until: Mapped[str | None] = mapped_column(String(64), index=True)
    replaces_protocol_id: Mapped[str | None] = mapped_column(ForeignKey("fasting_protocols.id"))
    change_reason: Mapped[str | None] = mapped_column(Text)


class FastingSession(Base):
    __tablename__ = "fasting_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    protocol_id: Mapped[str | None] = mapped_column(ForeignKey("fasting_protocols.id"))
    started_at: Mapped[str] = mapped_column(String(64), index=True)
    ended_at: Mapped[str | None] = mapped_column(String(64))
    duration_hours: Mapped[float | None] = mapped_column(Float)
    adherence_note: Mapped[str | None] = mapped_column(Text)
    symptoms_json: Mapped[dict | None] = mapped_column(JSON)


class WorkoutPlan(Base):
    __tablename__ = "workout_plans"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    name: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[str] = mapped_column(String(64))


class WorkoutPlanVersion(Base):
    __tablename__ = "workout_plan_versions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    plan_id: Mapped[str] = mapped_column(ForeignKey("workout_plans.id"), index=True)
    version_number: Mapped[int] = mapped_column(Integer)
    days_per_week: Mapped[int] = mapped_column(Integer)
    effective_from: Mapped[str] = mapped_column(String(64), index=True)
    effective_until: Mapped[str | None] = mapped_column(String(64), index=True)
    replaces_version_id: Mapped[str | None] = mapped_column(ForeignKey("workout_plan_versions.id"))
    change_reason: Mapped[str | None] = mapped_column(Text)
    exercises_json: Mapped[list] = mapped_column(JSON)


class Exercise(Base):
    __tablename__ = "exercises"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(128), index=True)
    target_muscles: Mapped[str] = mapped_column(String(256))
    equipment: Mapped[str | None] = mapped_column(String(128))
    preference_status: Mapped[str] = mapped_column(String(16), default="YES")


class WorkoutSession(Base):
    __tablename__ = "workout_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    workout_plan_version_id: Mapped[str | None] = mapped_column(ForeignKey("workout_plan_versions.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    duration_minutes: Mapped[int | None] = mapped_column(Integer)
    completed: Mapped[bool] = mapped_column(Boolean, default=True)
    session_rpe: Mapped[float | None] = mapped_column(Float)
    notes: Mapped[str | None] = mapped_column(Text)


class ExercisePerformance(Base):
    __tablename__ = "exercise_performances"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    session_id: Mapped[str] = mapped_column(ForeignKey("workout_sessions.id"), index=True)
    exercise_id: Mapped[str] = mapped_column(ForeignKey("exercises.id"), index=True)
    sets_completed: Mapped[int] = mapped_column(Integer)
    reps_per_set: Mapped[str] = mapped_column(String(64))
    load_kg: Mapped[float | None] = mapped_column(Float)
    rpe: Mapped[float | None] = mapped_column(Float)
    symptoms: Mapped[str | None] = mapped_column(Text)


class WeightMeasurement(Base):
    __tablename__ = "weight_measurements"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    weight_kg: Mapped[float] = mapped_column(Float)
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    recorded_at: Mapped[str] = mapped_column(String(64))
    date_precision: Mapped[str] = mapped_column(String(16), default="exact")
    source: Mapped[str] = mapped_column(String(32))
    verification_status: Mapped[str] = mapped_column(String(32))
    confidence: Mapped[str] = mapped_column(String(16))
    conditions: Mapped[str | None] = mapped_column(String(128))
    active_nutrition_version_id: Mapped[str | None] = mapped_column(ForeignKey("nutrition_plan_versions.id"))
    active_fasting_protocol_id: Mapped[str | None] = mapped_column(ForeignKey("fasting_protocols.id"))
    active_workout_version_id: Mapped[str | None] = mapped_column(ForeignKey("workout_plan_versions.id"))
    supersedes_id: Mapped[str | None] = mapped_column(String(64))
    correction_reason: Mapped[str | None] = mapped_column(Text)
    is_superseded: Mapped[bool] = mapped_column(Boolean, default=False)


class BodyMeasurement(Base):
    __tablename__ = "body_measurements"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    measurement_type: Mapped[str] = mapped_column(String(32), index=True)
    value_cm: Mapped[float] = mapped_column(Float)
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    recorded_at: Mapped[str] = mapped_column(String(64))
    source: Mapped[str] = mapped_column(String(32))
    verification_status: Mapped[str] = mapped_column(String(32))
    supersedes_id: Mapped[str | None] = mapped_column(String(64))
    is_superseded: Mapped[bool] = mapped_column(Boolean, default=False)


class BodyCompositionMeasurement(Base):
    __tablename__ = "body_composition_measurements"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    body_fat_pct: Mapped[float | None] = mapped_column(Float)
    lean_mass_kg: Mapped[float | None] = mapped_column(Float)
    method: Mapped[str] = mapped_column(String(64))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)


class FoodLog(Base):
    __tablename__ = "food_logs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    estimated_calories_kcal: Mapped[float | None] = mapped_column(Float)
    protein_g: Mapped[float | None] = mapped_column(Float)
    fat_g: Mapped[float | None] = mapped_column(Float)
    carbs_g: Mapped[float | None] = mapped_column(Float)
    fiber_g: Mapped[float | None] = mapped_column(Float)
    adherence_note: Mapped[str | None] = mapped_column(Text)
    details_json: Mapped[dict] = mapped_column(JSON)


class MedicalHistory(Base):
    __tablename__ = "medical_histories"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    summary: Mapped[str] = mapped_column(Text)
    observed_at: Mapped[str] = mapped_column(String(64))


class MedicalCondition(Base):
    __tablename__ = "medical_conditions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    condition_name: Mapped[str] = mapped_column(String(128))
    status: Mapped[str] = mapped_column(String(32))
    observed_at: Mapped[str] = mapped_column(String(64))


class Medication(Base):
    __tablename__ = "medications"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    name: Mapped[str] = mapped_column(String(128))
    dosage_note: Mapped[str | None] = mapped_column(String(128))
    effective_from: Mapped[str] = mapped_column(String(64))
    effective_until: Mapped[str | None] = mapped_column(String(64))


class LaboratoryResult(Base):
    __tablename__ = "laboratory_results"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    test_name: Mapped[str] = mapped_column(String(128))
    result_value: Mapped[str] = mapped_column(String(64))
    unit: Mapped[str | None] = mapped_column(String(32))
    observed_at: Mapped[str] = mapped_column(String(64))


class DailyActivity(Base):
    __tablename__ = "daily_activities"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    steps: Mapped[int | None] = mapped_column(Integer)
    sitting_hours: Mapped[float | None] = mapped_column(Float)
    activity_note: Mapped[str | None] = mapped_column(Text)


class SleepRecord(Base):
    __tablename__ = "sleep_records"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    duration_hours: Mapped[float | None] = mapped_column(Float)
    quality_rating: Mapped[int | None] = mapped_column(Integer)
    notes: Mapped[str | None] = mapped_column(Text)


class StressRecord(Base):
    __tablename__ = "stress_records"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    level_rating: Mapped[int | None] = mapped_column(Integer)
    notes: Mapped[str | None] = mapped_column(Text)


class RecoveryRecord(Base):
    __tablename__ = "recovery_records"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    readiness_rating: Mapped[int | None] = mapped_column(Integer)
    notes: Mapped[str | None] = mapped_column(Text)


class SymptomRecord(Base):
    __tablename__ = "symptom_records"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    symptom: Mapped[str] = mapped_column(String(128))
    severity: Mapped[str | None] = mapped_column(String(32))
    context: Mapped[str | None] = mapped_column(Text)


class Goal(Base):
    __tablename__ = "goals"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("user_profiles.id"))
    goal_type: Mapped[str] = mapped_column(String(64))
    description: Mapped[str] = mapped_column(Text)
    target_value: Mapped[float | None] = mapped_column(Float)
    target_unit: Mapped[str | None] = mapped_column(String(16))
    status: Mapped[str] = mapped_column(String(32), default="active")
    effective_from: Mapped[str] = mapped_column(String(64))
    effective_until: Mapped[str | None] = mapped_column(String(64))


class ScientificReference(Base):
    __tablename__ = "scientific_references"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    citation: Mapped[str] = mapped_column(Text)
    identifier: Mapped[str | None] = mapped_column(String(128))
    published_year: Mapped[int | None] = mapped_column(Integer)
    key_findings: Mapped[str] = mapped_column(Text)
    limitations: Mapped[str | None] = mapped_column(Text)


class Assessment(Base):
    __tablename__ = "assessments"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    category: Mapped[str] = mapped_column(String(64), index=True)
    status: Mapped[str] = mapped_column(String(32))
    summary: Mapped[str | None] = mapped_column(Text)
    observed_at: Mapped[str] = mapped_column(String(64))


class Hypothesis(Base):
    __tablename__ = "hypotheses"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    description: Mapped[str] = mapped_column(Text)
    supporting_evidence: Mapped[str] = mapped_column(Text)
    contradicting_evidence: Mapped[str] = mapped_column(Text)
    missing_information: Mapped[str] = mapped_column(Text)
    confidence: Mapped[str] = mapped_column(String(16))
    status: Mapped[str] = mapped_column(String(32))
    review_criteria: Mapped[str] = mapped_column(Text)
    observed_at: Mapped[str] = mapped_column(String(64))


class Decision(Base):
    __tablename__ = "decisions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    assessment_id: Mapped[str | None] = mapped_column(ForeignKey("assessments.id"))
    reference_id: Mapped[str | None] = mapped_column(ForeignKey("scientific_references.id"))
    summary: Mapped[str] = mapped_column(Text)
    rationale: Mapped[str] = mapped_column(Text)
    rejected_alternatives: Mapped[str | None] = mapped_column(Text)
    observed_at: Mapped[str] = mapped_column(String(64))


class Intervention(Base):
    __tablename__ = "interventions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    hypothesis_id: Mapped[str | None] = mapped_column(ForeignKey("hypotheses.id"))
    decision_id: Mapped[str | None] = mapped_column(ForeignKey("decisions.id"))
    description: Mapped[str] = mapped_column(Text)
    expected_outcome: Mapped[str] = mapped_column(Text)
    evaluation_criteria: Mapped[str] = mapped_column(Text)
    effective_from: Mapped[str] = mapped_column(String(64))
    effective_until: Mapped[str | None] = mapped_column(String(64))


class ProgressReview(Base):
    __tablename__ = "progress_reviews"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    intervention_id: Mapped[str | None] = mapped_column(ForeignKey("interventions.id"))
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    summary: Mapped[str] = mapped_column(Text)
    outcome_status: Mapped[str] = mapped_column(String(32))


class MemoryEntry(Base):
    __tablename__ = "memory_entries"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    scope: Mapped[str] = mapped_column(String(64))
    memory_type: Mapped[str] = mapped_column(String(32))
    title: Mapped[str] = mapped_column(String(128))
    content: Mapped[str] = mapped_column(Text)
    observed_at: Mapped[str] = mapped_column(String(64))


class EventRecord(Base):
    __tablename__ = "events"

    event_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    schema_version: Mapped[str] = mapped_column(String(16))
    event_type: Mapped[str] = mapped_column(String(64), index=True)
    entity_type: Mapped[str] = mapped_column(String(64), index=True)
    entity_id: Mapped[str] = mapped_column(String(64), index=True)
    observed_at: Mapped[str] = mapped_column(String(64), index=True)
    recorded_at: Mapped[str] = mapped_column(String(64))
    source: Mapped[str] = mapped_column(String(32))
    verification_status: Mapped[str] = mapped_column(String(32))
    confidence: Mapped[str] = mapped_column(String(16))
    supersedes_id: Mapped[str | None] = mapped_column(String(64))
    payload_json: Mapped[dict] = mapped_column(JSON)
