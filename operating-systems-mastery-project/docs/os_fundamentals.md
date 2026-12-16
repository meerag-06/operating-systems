# Operating Systems – Fundamentals

## 1. What is an Operating System?
An Operating System (OS) is system software that manages computer hardware and provides services for application programs and users.

## 2. Main functions
- Process management
- Memory management
- File management
- Device and I/O management
- Security and access control
- Resource allocation and error handling

## 3. Types of operating systems
- Batch OS
- Multiprogramming OS
- Time-sharing OS
- Real-time OS
- Distributed OS
- Network OS
- Embedded and mobile OS

## 4. Kernel and system calls
The **kernel** is the core part of an OS. It manages privileged operations and hardware resources. A **system call** is a controlled interface through which a program requests an OS service, such as file access or process creation.

## 5. Process management
A **process** is a program in execution. Common simplified process states are New, Ready, Running, Waiting/Blocked, and Terminated. The Process Control Block (PCB) stores information the OS needs to manage a process, such as its state, identifiers, and scheduling information.

## 6. CPU scheduling
- **FCFS:** First Come, First Served; processes run in arrival order.
- **SJF:** Shortest Job First; selects the shortest available CPU burst.
- **Priority:** Selects based on priority; starvation can occur without safeguards.
- **Round Robin:** Gives each ready process a fixed time quantum in turn.

Important metrics:
- Waiting Time = time spent waiting in the ready queue.
- Turnaround Time = Completion Time − Arrival Time.
- Response Time = First CPU Start Time − Arrival Time.

## 7. Threads and synchronization
A thread is an execution path within a process. Threads in one process share many resources. Synchronization tools such as locks help protect shared data. A critical section is code that accesses shared resources and must be protected against unsafe concurrent access.

## 8. Deadlocks
A deadlock is a situation where processes wait indefinitely for resources held by one another. Four necessary conditions are mutual exclusion, hold and wait, no preemption, and circular wait.

## 9. Memory management
- **Paging:** Divides virtual memory into fixed-size pages and physical memory into frames.
- **Virtual memory:** Gives processes an address space that can exceed currently available physical RAM, using storage as backing when needed.
- **Fragmentation:** Wasted memory space; internal and external fragmentation are common categories.

## 10. File systems
A file system organizes and stores files and directories on storage devices. It manages naming, metadata, access permissions, and allocation of storage space.
