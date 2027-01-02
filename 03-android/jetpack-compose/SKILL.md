---
name: "jetpack-compose"
description: "Build predictable, jank-free, accessible Jetpack Compose UIs with Unidirectional Data Flow, state hoisting, collectAsStateWithLifecycle, safe side-effects, and stable recomposition."
license: "MIT"
---

# Jetpack Compose Modern UI Architecture

## When to Use
- Building or refactoring Android screens, reusable components, or navigation in Jetpack Compose.
- Fixing recomposition bugs, lost state on rotation/process death, or side-effect leaks.

## When Not to Use
- Legacy XML View/RecyclerView maintenance unrelated to Compose.

## Purpose
Keep Compose UI declarative, fast, previewable, and accessible via UDF, clean hoisting, safe effect APIs, and lifecycle-aware Flows.

## Decision Rules
- **If** Collecting ViewModel StateFlow in Compose on Android -> **Then** Use collectAsStateWithLifecycle()—avoid raw collectAsState().
- **If** Deciding state ownership -> **Then** Business/screen state -> ViewModel StateFlow; ephemeral UI surviving rotation/process death -> rememberSaveable; local animation/toggle -> remember.
- **If** Running suspend work or listeners from Compose -> **Then** Use keyed LaunchedEffect, DisposableEffect (with onDispose), or rememberUpdatedState—NEVER run side-effects inside the Composable body.
- **If** Rendering LazyColumn/LazyRow -> **Then** Provide stable key={it.id}, contentType, and @Immutable UI models.
- **If** Creating interactive icons/controls -> **Then** Add contentDescription/semantics and >=48dp touch targets.

## Workflow
1. 1. Define @Immutable UiState + Event sealed interface.
2. 2. Split Route (connects ViewModel + collectAsStateWithLifecycle) from Stateless Screen (state, onEvent, modifier=Modifier).
3. 3. Guard Side-Effects & Recomposition: Key effects cleanly, use derivedStateOf for scroll/input state.
4. 4. Verify Dark Mode, font scaling, >=48dp touch targets, Previews, and semantics tests.

## Output Contract
- **compose_contract:**
  - @Immutable UiState + Event
  - Thin Route + Stateless Previewable Screen
  - Lifecycle-safe Flow & accessible semantics

## Failure Recovery
- **Failure:** One-shot snackbar/navigation event replays after rotation -> **Recovery:** Model as consumed state field with explicit onEventConsumed callback or lifecycle-aware buffered Channel.

## Anti-Patterns
- Passing ViewModel into reusable child Composables.
- Launching coroutines or mutating state directly inside Composable body.
- Using plain collectAsState() or omitting LazyColumn keys.

## Worked Example
- **scenario:** Stateless NotesScreen with scroll-to-top FAB.
- **structure:** NotesRoute collects vm.uiState.collectAsStateWithLifecycle() -> NotesScreen(state, onEvent, modifier) uses LazyColumn(key={it.id}) + derivedStateOf { listState.firstVisibleItemIndex > 3 }.

## Auto-Switch Triggers (Load Next Skill When)
- If Profiling Compose frame drops -> load `android-performance`
- If Writing Compose semantics UI tests -> load `android-testing`
- If Auditing accessibility contrast and screen readers -> load `accessibility-design`

## Verification Checklist
- [ ] ViewModel Flows collected via collectAsStateWithLifecycle().
- [ ] Screen Composable is stateless and accepts Modifier = Modifier.
- [ ] Zero side-effects inside composition body.
- [ ] Lazy lists use stable keys + immutable models; touch targets >=48dp.
