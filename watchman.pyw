import argparse
import signal
import threading
import time

#Stop controller to handle graceful shutdown
class StopController:
    def __init__(self) -> None:
        self.stop_event = threading.Event()

    def request_stop(self, *_args) -> None:
        self.stop_event.set()

#scan cycle logic
def run_scan_cycle() -> None:
    # Logique Watchman (psutil, filtrage CIDR, CSV/log, plyer)
    pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Watchman network monitor")
    parser.add_argument("--interval", type=float, default=5.0, help="Pause en secondes")
    parser.add_argument("--once", action="store_true", help="Exécute un seul cycle et quitte")
    parser.add_argument("--max-cycles", type=int, default=0, help="0 = infini")
    args = parser.parse_args()

    controller = StopController()
    signal.signal(signal.SIGINT, controller.request_stop)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, controller.request_stop)

    cycle = 0
    try:
        while not controller.stop_event.is_set():
            cycle += 1
            try:
                run_scan_cycle()
            except Exception as exc:
                # Log l'erreur au lieu de tuer le processus en silence
                print(f"[ERREUR cycle {cycle}] {exc}")

            if args.once or (args.max_cycles > 0 and cycle >= args.max_cycles):
                break

            # Attente interruptible : sort immédiatement si on demande l'arrêt
            controller.stop_event.wait(timeout=args.interval)
    finally:
        print("Watchman arrêté proprement.")


if __name__ == "__main__":
    main()