import Facts
/-
The reasoning of the toy study, and the five planted claims of toy/report_flawed.md, in Lean 4 (core only).

What this file certifies: each theorem follows from the generated facts and the stated rules. It does not
certify that the facts are right, that the rules were the right ones, or that nothing is missing (section 7).
Anchor: toy/PREREG.md and toy/results.json, not the prose report.
-/
namespace Case
open Case.Facts

def Facts.Frac.lt (a b : Frac) : Bool := decide (a.num * b.den < b.num * a.den)
def alpha : Frac := ⟨5, 100⟩

/-! ## 1. The registered decision (PREREG section 3) -/

def supported : Bool := p.lt alpha

theorem not_supported : supported = false := by decide

/-- By construction the effect is real. The registered test missed it: a NOT DETECTED result sitting on top of
    a true effect, in this very data set. -/
theorem missed_a_real_effect : trueEffect ≠ 0 ∧ supported = false := by decide

/-- Such a miss is the usual outcome here, not a freak: most seeds give it. -/
theorem miss_is_common : 2 * seedsNotDetected > seedsTried := by decide

/-! ## 2. Planted claim E1: "80% power at the MDE, nothing found, so an effect of that size is ruled out"

"Power" is encoded as a frequency over a finite list of samples. That is a stand-in for the probability
statement; the counter-model only needs one miss to be possible. -/

structure Sample where
  effect : Nat
  detected : Bool
deriving DecidableEq

def powerAtLeast80 (ss : List Sample) : Prop :=
  10 * (ss.filter (·.detected)).length ≥ 8 * ss.length

def RuledOut (mde : Nat) : Prop :=
  ∀ ss : List Sample, (∀ s ∈ ss, s.effect ≥ mde) → powerAtLeast80 ss →
    ∀ s ∈ ss, s.detected = false → s.effect < mde

theorem E1_ruled_out_is_invalid : ¬ RuledOut mdeInSample := by
  intro h
  let ss : List Sample := [⟨150, true⟩, ⟨150, true⟩, ⟨150, true⟩, ⟨150, true⟩, ⟨150, false⟩]
  have h1 : ∀ s ∈ ss, s.effect ≥ mdeInSample := by decide
  have h2 : powerAtLeast80 ss := by unfold powerAtLeast80; decide
  have h3 := h ss h1 h2 ⟨150, false⟩ (by decide) rfl
  exact absurd h3 (by decide)

/-- In this data set the conclusion of E1 happens to be true (the real effect is below the MDE). The argument
    is still invalid: a true conclusion reached by a step that does not hold. -/
theorem E1_conclusion_true_by_luck : trueEffect.natAbs < mdeInSample := by decide

/-! ## 3. Planted claim E3: "the test detects any true relation of 0.15 or stronger" -/

inductive EffectKind | inSample | population
deriving DecidableEq

structure Mde where
  kind : EffectKind
  plantedLag : Nat
  value : Nat

def mdeRegistered : Mde := ⟨.inSample, mdePlantedLag, mdeInSample⟩

/-- The registered MDE is an in-sample size; the report read it as a size of the true relation. -/
theorem E3_mde_is_in_sample : mdeRegistered.kind ≠ EffectKind.population := by decide
/-- For the underlying relation the figure is larger. -/
theorem E3_population_mde_is_larger : mdeRegistered.value < mdePopulation := by decide
/-- The MDE was simulated with the effect at one lag; the observed minimum sits at another. -/
theorem planted_lag_differs_from_observed : mdeRegistered.plantedLag ≠ lStar := by decide
/-- Read from the simulation results of the registered run: planted at any lag of the set, the in-sample MDE
    on the grid is the same. With other simulation seeds lag 0 and lag 6 fall below the 80% line in some runs
    (toy/mde_seed_check_output.txt), so this is a fact about one run. -/
theorem mde_same_at_every_lag :
    mdeInSampleByLag.all (fun e => e.2 == mdeInSample) = true ∧ mdeInSampleByLag.map (·.1) = lags := by decide
/-- The observed minimum is not at the lag where the effect really is. -/
theorem observed_lag_is_not_the_true_lag : lStar ≠ trueLag := by decide

/-! ## 4. Planted claim E2: "the held-out months had not been seen by anyone" (PREREG section 0, item S2) -/

inductive Viewer | program | analyst
deriving DecidableEq

def saw (v : Viewer) (month : Nat) : Bool :=
  match v with
  | .program => programReadHoldout
  | .analyst => decide (month ≤ analystSawThrough)

def holdout : List Nat := (List.range (holdoutLast + 1)).filter (fun m => decide (m ≥ holdoutFirst))

theorem unseen_by_program : holdout.all (fun m => !saw .program m) = true := by decide
theorem E2_not_unseen_by_everyone : holdout.all (fun m => !saw .analyst m) = false := by decide
theorem months_unseen_by_everyone :
    (holdout.filter (fun m => !saw .program m && !saw .analyst m)).length = 10 ∧ holdout.length = 24 := by decide

/-! ## 5. Planted claim E4: only the two blocks that fit were reported (PREREG section 4: all six) -/

theorem E4_two_of_six_blocks_negative :
    (blocks.filter (fun x => decide (x < 0))).length = 2 ∧ blocks.length = 6 := by decide
theorem E4_one_block_clearly_positive : blocks.any (fun x => decide (x > 150)) = true := by decide

/-! ## 6. Planted claim E5: "there is no sign of a relation at any lag" -/

/-- Every lag has the hypothesised sign. "No sign" is false of the report's own table. -/
theorem E5_every_lag_has_the_hypothesised_sign : corrByLag.all (fun x => decide (x < 0)) = true := by decide

/-! ## 7. Ledger of what is NOT checked here (a plain list, outside the logic) -/

inductive Status | measured | simulated | byConstruction | copiedFromSpec | assumedUnchecked

structure Premise where
  statement : String
  source : String
  status : Status

def ledger : List Premise := [
  ⟨"p, correlations by lag, block correlations", "Facts.lean, generated from toy/results.json", .measured⟩,
  ⟨"in-sample and population MDE; same at every lag", "toy/results.json (400 draws per cell)", .simulated⟩,
  ⟨"a true effect of -0.10 at lag 3 exists", "toy/study.py", .byConstruction⟩,
  ⟨"the analyst had seen the outcome through month 290", "toy/PREREG.md section 0", .copiedFromSpec⟩,
  ⟨"the circular-shift p value is valid for these series", "size checked by simulation only", .assumedUnchecked⟩,
  ⟨"the frequency encoding of power in section 2 is faithful enough", "this file", .assumedUnchecked⟩,
  ⟨"no premise is missing from this list", "cannot be checked from inside", .assumedUnchecked⟩ ]

#print axioms not_supported
#print axioms E1_ruled_out_is_invalid
#print axioms months_unseen_by_everyone

end Case
