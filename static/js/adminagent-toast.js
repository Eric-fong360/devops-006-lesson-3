/* ==========================================================================
   AdminAgent Executive Toast Notification System
   Exposes window.AdminAgentToast.show({ level, title, message, timeout })
   ========================================================================== */
(function () {
    "use strict";

    var REGION_ID = "adminagentToastRegion";

    var LEVELS = {
        success: { title: "ជោគជ័យ", icon: "check" },
        error: { title: "កំហុស", icon: "alert-circle" },
        danger: { title: "កំហុស", icon: "alert-circle" },
        warning: { title: "ព្រមាន", icon: "alert-triangle" },
        warn: { title: "ព្រមាន", icon: "alert-triangle" },
        info: { title: "ដំណឹង", icon: "info" }
    };

    var ICONS = {
        "check": '<path d="M20 6 9 17l-5-5"/>',
        "alert-circle": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
        "alert-triangle": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
        "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
        "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'
    };

    function svg(name) {
        return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" ' +
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" ' +
            'stroke-linejoin="round" aria-hidden="true">' + (ICONS[name] || ICONS.info) + "</svg>";
    }

    function getRegion() {
        var region = document.getElementById(REGION_ID);
        if (!region) {
            region = document.createElement("div");
            region.id = REGION_ID;
            region.className = "adminagent-toast-region";
            region.setAttribute("role", "status");
            region.setAttribute("aria-live", "polite");
            document.body.appendChild(region);
        }
        return region;
    }

    function buildToast(options) {
        var level = String(options.level || "info").toLowerCase();
        var meta = LEVELS[level] || LEVELS.info;

        var toast = document.createElement("div");
        toast.className = "adminagent-toast";
        toast.setAttribute("data-toast-level", level);

        var icon = document.createElement("div");
        icon.className = "adminagent-toast__icon";
        icon.innerHTML = svg(meta.icon);

        var content = document.createElement("div");
        content.className = "adminagent-toast__content";

        var title = document.createElement("span");
        title.className = "adminagent-toast__title";
        title.textContent = options.title || meta.title;

        var message = document.createElement("p");
        message.className = "adminagent-toast__message";
        message.textContent = options.message || "";

        content.appendChild(title);
        content.appendChild(message);

        var close = document.createElement("button");
        close.type = "button";
        close.className = "adminagent-toast__close";
        close.setAttribute("aria-label", "បិទ");
        close.innerHTML = svg("x");

        var progress = document.createElement("div");
        progress.className = "adminagent-toast__progress";

        toast.appendChild(icon);
        toast.appendChild(content);
        toast.appendChild(close);
        toast.appendChild(progress);

        return { toast: toast, progress: progress, close: close };
    }

    function dismiss(toast) {
        if (toast.classList.contains("is-leaving")) return;
        toast.classList.remove("is-visible");
        toast.classList.add("is-leaving");
        window.setTimeout(function () {
            if (toast.parentNode) toast.parentNode.removeChild(toast);
        }, 350);
    }

    function show(options) {
        options = options || {};
        var region = getRegion();
        var built = buildToast(options);
        var toast = built.toast;
        var timeout = options.timeout === undefined ? 6000 : Number(options.timeout);

        region.appendChild(toast);

        // Trigger the entrance transition on the next frame.
        window.requestAnimationFrame(function () {
            window.requestAnimationFrame(function () {
                toast.classList.add("is-visible");
            });
        });

        built.close.addEventListener("click", function () {
            dismiss(toast);
        });

        if (timeout > 0) {
            built.progress.style.animation =
                "adminagent-toast-countdown " + timeout + "ms linear forwards";
            window.setTimeout(function () {
                dismiss(toast);
            }, timeout);
        } else {
            built.progress.style.display = "none";
        }

        return toast;
    }

    function showFromElement(el) {
        show({
            level: el.getAttribute("data-level") || "info",
            title: el.getAttribute("data-title") || "",
            message: el.getAttribute("data-message") || el.textContent || "",
            timeout: el.getAttribute("data-timeout") || undefined
        });
    }

    function init() {
        var payloads = document.querySelectorAll("[data-adminagent-toast]");
        Array.prototype.forEach.call(payloads, function (el, index) {
            window.setTimeout(function () {
                showFromElement(el);
            }, index * 150);
        });
    }

    window.AdminAgentToast = { show: show, dismiss: dismiss };

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
})();
