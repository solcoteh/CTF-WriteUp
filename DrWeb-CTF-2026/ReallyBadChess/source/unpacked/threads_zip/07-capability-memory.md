# Thread 07-capability-memory: What does the code do with memory manipulation/allocation, or is it absent?

## Thread report

1. Answer: Memory use is ordinary native C++ allocation and buffer copying. `operator new/delete` allocate/free the 0x1038-byte game object and libstdc++ string/vector storage; `memcpy/memmove/memset` only copy/clear game board/state or container buffers; `memcmp` only compares strings. There is no executable-memory allocation, `mmap`/`mprotect`, process-memory read/write, or injection behavior.
2. Confidence: High — all raw `mem*` callers, allocator callers, the 75-import list, and strings were read.
3. Evidence:
   - `0x001105fc` — main creates/uses game via `FUN_0010e04a` and stack `std::string`s; no memory-protection tricks.
   - `0x0010e04a` — `operator_new(0x1038)` + constructor `FUN_00103b42`; frees old game by destructor `FUN_00104dea` + `operator_delete`.
   - `0x00104f22` — `memcpy(param_1 + 0xfc0, param_2, 0x40)` copies 64-square board.
   - `0x00104f58` — `memset`/`memcpy` callers inside move application (board/state buffers only).
   - `0x0010bb95`, `0x0010bf88`, `0x0010c010`, `0x0010c101` — `memmove` inside libstdc++ vector/deque/string template helpers in own address range.
   - `0x00110a8f`, `0x00110f6d` — `memcmp` inside string comparison wrappers.
   - imports — no `mmap`, `mprotect`, `munmap`, `mremap`, `shm_open`, `dlopen`, `dlsym`, `ptrace`, `process_vm_readv/writev`.
4. Database writes:
   - `0x001105fc` — pre comment — "no high-risk memory capability: read ...; checked 75 imports/strings; only normal operator new/delete, memcpy/memmove/memset, memcmp/strlen."
   - `0x00104f22` — pre comment — board 0x40-byte memcpy helper.
   - `0x00104f58` — pre comment — memset/memcpy move-state caller.
   - `0x00110a8f` — pre comment — string memcmp equality wrapper.
   - `0x0010bb95`, `0x0010bf88`, `0x0010c010`, `0x0010c101` — pre comments — memmove libstdc++ container helpers.
   - `0x00110f6d` — pre comment — string compare helper using memcmp.
5. Assumptions created or retired: none.
6. New threads: none.
