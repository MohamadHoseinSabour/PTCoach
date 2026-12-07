# Temporal & Relational Data Model

## Core Entities
Implemented in `src/database/models.py` using SQLAlchemy 2.x (`DeclarativeBase`, `Mapped`, `mapped_column`):
- **Profile & Goals**: `UserProfile`, `ProfileObservation`, `Goal`, `ConsultationSession`
- **Measurements**: `WeightMeasurement`, `BodyMeasurement`, `BodyCompositionMeasurement`
- **Medical & Lifestyle**: `MedicalHistory`, `MedicalCondition`, `Medication`, `LaboratoryResult`, `DailyActivity`, `SleepRecord`, `StressRecord`, `RecoveryRecord`, `SymptomRecord`
- **Nutrition & Fasting**: `NutritionPlan`, `NutritionPlanVersion`, `FoodLog`, `FastingProtocol`, `FastingSession`
- **Training**: `WorkoutPlan`, `WorkoutPlanVersion`, `Exercise`, `WorkoutSession`, `ExercisePerformance`
- **Reasoning & Evidence**: `Assessment`, `Hypothesis`, `Intervention`, `Decision`, `ProgressReview`, `ScientificReference`, `MemoryEntry`, `Event`

## Common Audit & Temporal Properties
Records carry: `id`, `schema_version`, `observed_at`, `recorded_at`, `date_precision`, `effective_from`, `effective_until`, `unit`, `source`, `verification_status`, `confidence`, `consultation_session_id`, `supersedes_id`, and `correction_reason`.

## Corrections & Redactions
- Corrections append a new record referencing `supersedes_id`; the superseded record is marked `is_superseded=True` in projections rather than overwritten.
- Explicit user deletion/redaction requests remove the target data from canonical storage, audit-log the action category without retaining redacted content, and trigger a projection rebuild.
