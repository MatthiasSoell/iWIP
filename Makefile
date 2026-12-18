SKILL_DIR := .agents/skills/iwip-planungsagent

.PHONY: qa qa-agent qa-prompts qa-journal qa-markdown qa-final qa-hugo qa-navigation

qa: qa-agent

qa-agent: qa-prompts qa-journal qa-markdown qa-final qa-navigation qa-hugo
	@echo "QA completed successfully."

qa-prompts:
	@python3 scripts/check_paket.py
	@python3 scripts/test_paket.py
	@test -f $(SKILL_DIR)/publikation/check.md
	@test -f $(SKILL_DIR)/publikation/literatur.md
	@echo "Prompt files OK."

qa-markdown:
	markdownlint-cli2 --config .markdownlint-cli2.jsonc README.md "$(SKILL_DIR)/**/*.md" "project_governance/**/*.md"
	@echo "Markdownlint OK (markdownlint-cli2)."

qa-journal:
	@python3 scripts/test_journal.py
	@python3 scripts/test_check_h03_journal.py

qa-final:
	@python3 scripts/test_final.py


qa-navigation:
	@python3 scripts/test_check_navigation.py

qa-hugo:
	hugo --quiet
	python3 scripts/check_navigation.py public/index.html public --shared
	python3 scripts/check_navigation.py public/praesentation/oer/warum_oer/index.html public --shared
	@echo "Hugo build OK."

.PHONY: benchmark-tech benchmark-didactic benchmark-all benchmark-compare benchmark-h09a benchmark-h09b qa-benchmarks
REPETITIONS ?= 1
BENCHMARK = python3 scripts/run_benchmarks.py --live --repetitions $(REPETITIONS)

qa-benchmarks:
	@python3 -m unittest discover -s scripts -p 'test_*benchmark*.py'
	@python3 scripts/test_run_h04.py

benchmark-tech:
	$(BENCHMARK) --group tech

benchmark-didactic:
	$(BENCHMARK) --group didactic --evaluate

benchmark-all:
	$(BENCHMARK) --group all --evaluate

benchmark-compare:
	$(BENCHMARK) --group compare --evaluate --pairwise

benchmark-h09a:
	$(BENCHMARK) --cases H09a --conditions iwip baseline --evaluate --pairwise

benchmark-h09b:
	$(BENCHMARK) --cases H09b --conditions iwip baseline --evaluate --pairwise

.PHONY: feedback-pilot feedback-check
feedback-pilot:
	python3 scripts/run_feedback.py --live --repetitions $(REPETITIONS)

feedback-check:
	python3 scripts/run_feedback.py --live --calibrate

.PHONY: feedback-open benchmark-h09b-dynamic
feedback-open:
	python3 scripts/run_consultation.py open --live $(if $(LIMIT),--limit $(LIMIT)) $(if $(RESUME),--resume $(RESUME))

benchmark-h09b-dynamic:
	python3 scripts/run_consultation.py dynamic --live $(if $(LIMIT),--limit $(LIMIT)) $(if $(RESUME),--resume $(RESUME))

.PHONY: benchmark-h09b-reflection
benchmark-h09b-reflection:
	python3 scripts/run_reflection.py --live --turns $(or $(TURNS),4) $(if $(RESUME),--resume $(RESUME))

.PHONY: benchmark-triad
benchmark-triad:
	python3 scripts/run_triad.py --live --limit $(or $(LIMIT),3) $(if $(RESUME),--resume $(RESUME))

.PHONY: benchmark-goal
benchmark-goal:
	python3 scripts/run_goal.py --live --limit $(or $(LIMIT),6) $(if $(RESUME),--resume $(RESUME))

.PHONY: benchmark-goal-series
benchmark-goal-series:
	python3 scripts/run_goal_series.py --live --limit $(or $(LIMIT),30) $(if $(RESUME),--resume $(RESUME))

.PHONY: benchmark-r16
benchmark-r16:
	python3 scripts/run_r16.py --live --limit $(or $(LIMIT),$(if $(filter 1,$(DIALOG)),30,18)) $(if $(RESUME),--resume $(RESUME)) $(if $(filter 1,$(DIALOG)),--dialog)

.PHONY: benchmark-r16-replikation
benchmark-r16-replikation:
	python3 scripts/run_r16_replica.py --live --limit $(or $(LIMIT),12) $(if $(RESUME),--resume $(RESUME))
