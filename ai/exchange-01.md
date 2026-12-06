---
id: 1
date: 2026-12-06
tool: Claude (claude.ai mobile app, agent mode)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary
Asked the assistant to explain the TSIS #01 assignment and do all tasks, attaching the assignment PDF, the submission guide, the repository template and screenshots of the MS Forms submission form.

## Exact prompt
> Объясни что делать и сделай все задания
>
> (attachments: Lesson 14 - Software Engineering - TSIS 01.pdf, TSIS #01 Submission Guide 1.pdf, tsis01-template 1.zip, 4 screenshots of the Teams assignment and MS Forms questions 1–9)

## Complete response
> Начинаю делать всё сразу: сайт на 3 языках (kk/ru/en), репозиторий по шаблону со всеми docs, CSV, диаграммами, 6+ AI-обменами, плюс 01_Report.pdf, 03_AI_Evidence.pdf и 05_presentation.pptx. Пока я собираю, сделай 3 вещи — их могу сделать только ты:
>
> 1. **GitHub:** подключи GitHub в настройках claude.ai (Settings → Connectors), и создай **публичный** пустой репозиторий `tsis01-24B031714`. Тогда я сам запушу коммиты и тег v1.0 и дам тебе 40-символьный SHA. С телефона пушить самому почти нереально.
> 2. **InfinityFree:** зарегистрируйся на infinityfree.com и создай бесплатный поддомен (например `yerassyl.free.nf` или подобный) — пришли мне адрес. Потом загрузишь мои файлы через File Manager.
> 3. **Ответь коротко**, чтобы на сайте была правда, а не выдумки:
>    - Специальность в КБТУ (Information Systems? Computer Systems?) и курс
>    - Школа (название, город) и год окончания
>    - Хобби/достижения/внеучебка, которые можно публиковать (могу указать твои 3D-каналы NEURIX.kz/INSIDEX и Fenix AI?)
>    - Публичный контакт: какой email/Telegram/Instagram можно показать
>
> Если ответа не будет — оставлю нейтральные формулировки без выдуманных фактов.

(After this message the assistant planned the work as the backlog in `docs/01_requirements.md`: requirements → design → AI-generated first version → tests → agentic review → deployment.)

## Output used
- Work plan and split of responsibilities (what the AI can do vs. what only the student can do: GitHub account, InfinityFree account, personal facts, manual testing with another person).
- Backlog order and two iterations in `docs/01_requirements.md`; requirement IDs in `docs/requirements.csv`.

## Problems found
- The assistant could not know personal facts (major, high school, contact) — risk of fabricated content.
- The assistant cannot create accounts or push to GitHub without a connection.

## Changes made
- Unknown personal facts were kept as explicit placeholders (`[[MAJOR]]`, `[[SCHOOL]]`, `[[EMAIL]]`, `[[GITHUB]]`) until provided by the student, instead of being invented.

## Verification sources
- Lesson 14 TSIS 01 PDF (tasks T1–T8, required content, definition of done) and TSIS #01 Submission Guide (repository structure, file formats, website markers).
