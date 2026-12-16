# 01 – Operating System Basics

## 1. What is an operating system?
Software that sits between the **hardware** and **programs**. It manages the CPU, memory, files and devices, and gives programs a safe, simple way to use them.

```mermaid
flowchart TB
    U[User] --> A[Applications: Chrome, VS Code, your Java app]
    A -->|system calls| K
    subgraph OS["Operating system"]
        K[Kernel: process, memory, file, device management]
    end
    K --> H[Hardware: CPU, RAM, disk, network card]
```

**Main jobs:** process management, memory management, file system, device (I/O) management, security and protection, networking.

### Kernel
The core of the OS that runs with full hardware access.

| Type | Idea | Example |
|---|---|---|
| **Monolithic** | All services (file system, drivers, memory) in one big kernel | Linux |
| **Microkernel** | Kernel keeps only the minimum; services run as user programs | QNX, Minix |
| **Hybrid** | Mix of both | Windows, macOS (XNU) |

**Shell vs kernel:** the shell (bash, zsh) is a program that reads your commands and asks the kernel to run them.

### User mode vs kernel mode
- **User mode:** where apps run; can't touch hardware directly. A bug crashes only that app.
- **Kernel mode:** full access. Switching happens through **system calls** and interrupts.

### System calls
The way a program asks the kernel to do something: `fork()`, `exec()`, `open()`, `read()`, `write()`, `close()`, `wait()`, `exit()`, `kill()`, `mmap()`. In Java, `new FileInputStream("a.txt")` eventually calls `open()`.

### Types of OS
Batch, multiprogramming (keep CPU busy by switching when one job waits), multitasking/time-sharing (switch fast so many users feel served), real-time (strict deadlines: car airbags, pacemakers; hard vs soft real-time), distributed, embedded.

## 2. Process vs program vs thread
- **Program:** a file on disk (passive).
- **Process:** a program **in execution**, with its own memory (code, data, heap, stack), open files, and a PCB.
- **Thread:** a lightweight unit of execution **inside** a process; threads share the code, data and heap but each has its own stack, registers and program counter.

```mermaid
flowchart LR
    subgraph Process["Process memory layout"]
        direction TB
        S["Stack (grows down): function calls, locals"]
        G[" ... free ... "]
        H["Heap (grows up): malloc / new"]
        D["Data: global and static variables"]
        T["Text: program code"]
    end
```

| | Process | Thread |
|---|---|---|
| Memory | Separate | Shared within the process |
| Creation and switching | Slower | Faster |
| Communication | IPC (slower) | Shared memory (needs locking) |
| Crash | Isolated | Can take down the whole process |
| Example | Each Chrome tab is a process | Many request threads inside one Tomcat process |

**User-level vs kernel-level threads:** user threads are managed by a library, fast but one blocking call can block all; kernel threads are managed by the OS. Java's platform threads map 1:1 to kernel threads; Java 21 virtual threads are many user-level threads on few kernel threads (M:N).

## 3. Process states

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Ready : admitted
    Ready --> Running : scheduler dispatch
    Running --> Ready : time slice over / preempted
    Running --> Waiting : I/O or event wait
    Waiting --> Ready : I/O done
    Running --> Terminated : exit
    Terminated --> [*]
```

**Zombie process:** finished, but its parent hasn't read its exit status (`wait()`), so its entry stays in the process table. **Orphan process:** the parent died first; `init`/`systemd` adopts it.

## 4. PCB and context switch
**PCB (Process Control Block):** the OS's record of a process: PID, state, program counter, CPU registers, memory info (page table), open files, priority, parent.

**Context switch:** saving the running process's state into its PCB and loading another's. It's pure **overhead** (no useful work), so too-small time slices waste CPU. Thread switches are cheaper than process switches (same address space, no page-table/TLB change).

## 5. fork() and exec()
- `fork()` creates a **copy** of the current process. It returns `0` in the child and the child's PID in the parent. Memory is shared **copy-on-write** until one side writes.
- `exec()` **replaces** the current process's program with a new one.
- A shell runs `ls` by `fork()` + `exec("ls")` in the child, while the parent `wait()`s.

**How many processes does this create?** `fork(); fork(); fork();` → 2³ = **8** processes in total (7 new).

## 6. Inter-process communication (IPC)

| Method | Idea |
|---|---|
| Pipe | One-way byte stream between related processes (`ls` piped into `grep java`) |
| Named pipe (FIFO) | Pipe with a name, for unrelated processes |
| Message queue | OS-managed queue of messages |
| Shared memory | Fastest: both map the same memory; needs semaphores to sync |
| Sockets | Communication over a network (or locally); used by web servers and DBs |
| Signals | Small notifications (`SIGKILL`, `SIGTERM`, Ctrl+C = `SIGINT`) |

## 7. Interview questions
1. **What is a kernel?** The core of the OS with full hardware access; manages CPU, memory and devices.
2. **What happens when you boot a computer?** BIOS/UEFI runs a self-test (POST) → finds the bootloader (GRUB) → bootloader loads the kernel → kernel starts `init`/`systemd` → services and login.
3. **Process vs thread in one line?** A process has its own memory; threads share their process's memory.
4. **Why are threads called lightweight?** Creating and switching them doesn't require new memory spaces.
5. **What is multiprogramming vs multitasking vs multiprocessing?** Many programs in memory to keep the CPU busy; fast switching so they seem simultaneous; more than one CPU actually running in parallel.
6. **What is an interrupt?** A signal (from hardware like a keyboard/timer, or software) that makes the CPU pause, run a handler, then continue.
7. **What is a daemon?** A background process with no terminal (sshd, cron, dockerd).
8. **Zombie vs orphan?** Dead child not yet reaped vs live child whose parent died.
9. **What is a system call?** The interface for a user program to request a kernel service.
10. **What is spooling?** Putting jobs in a buffer (disk) so a slow device can take them at its own speed (print queue).
