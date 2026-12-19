# Logos Predictor v1.0.1

Read protocol.md first. The three Hebrew forecasts are unscored. The source is [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901). The discovery baseline is [Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant/tree/9e9a34fb4a62b2f5a11dad5e81675304de8a9387). No corpus is bundled.

Python 3.11 or newer and Git. Run from the extracted directory. Keep original line endings. These checks do not open the test data.

~~~sh
python -B test_engine.py
python engine.py plan
~~~

Preserve this SHA-256 separately before scoring. It covers forecast.json including the protocol, engine and test hashes. A local hash cannot establish a date by itself.

fe5f44e0b37ebc3f52c0e37dc2de66569bed5684095c6037775d0cf4f814007e

## Only after freezing the forecast

Use a fresh clone. The engine reads the specified commit even if HEAD has moved. It refuses a changed protocol, code, tests or lock and refuses to overwrite an existing report.

~~~sh
git clone --no-checkout https://github.com/openscriptures/morphhb.git morphhb
python engine.py score morphhb fe5f44e0b37ebc3f52c0e37dc2de66569bed5684095c6037775d0cf4f814007e report.json
~~~

Read all three entries under tests. Observed counts are verse counts. Ratio is observed divided by expected. All three gates must pass for each success. A technical abort yields no scientific result.

## Optional separate mechanical check

From the pinned Logos Invariant repository root run this command. Compare the returned repairs and gap with forecast.json. The repository solver checks the analytic prediction internally.

~~~sh
python -B -c "from geometry.verify import run_case; print(run_case(161))"
~~~
