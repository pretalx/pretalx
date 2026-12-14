// SPDX-FileCopyrightText: 2026-present Tobias Kunze
// SPDX-License-Identifier: Apache-2.0

/* Moves the current password field of a login data form into a popover
 * that opens on submit, IFF the submitted changes need the password. */
const setupCurrentPassword = (input) => {
    const form = input.form
    const group = input.closest(".form-group")
    if (!form || !group || group.querySelector(".invalid-feedback")) return

    const needsPassword = () => {
        const email = form.elements.email
        return Boolean(
            (email && !email.disabled && email.value !== email.dataset.initial) ||
                form.elements.password?.value ||
                form.elements.logout_others?.checked,
        )
    }

    const popover = document.createElement("div")
    popover.popover = "auto"
    popover.className = "current-password-popover"
    popover.setAttribute("role", "dialog")
    popover.setAttribute("aria-labelledby", `${input.id}-prompt`)
    const prompt = document.createElement("p")
    prompt.id = `${input.id}-prompt`
    prompt.textContent = input.dataset.confirmPrompt
    const confirm = document.createElement("button")
    confirm.type = "button"
    confirm.className = "btn btn-success btn-block"
    popover.append(prompt, group, confirm)
    form.append(popover)

    let submitter = null
    const submit = () => form.requestSubmit(submitter)

    form.addEventListener(
        "submit",
        (event) => {
            if (popover.matches(":popover-open") || !needsPassword()) return
            event.preventDefault()
            event.stopImmediatePropagation()
            submitter = event.submitter
            confirm.textContent = submitter?.textContent.trim() ?? ""
            popover.showPopover()
            input.focus()
        },
        true,
    )
    confirm.addEventListener("click", submit)
    input.addEventListener("keydown", (event) => {
        if (event.key !== "Enter") return
        event.preventDefault()
        submit()
    })
}

onReady(() => {
    document
        .querySelectorAll("input[data-confirm-prompt]")
        .forEach(setupCurrentPassword)
})
