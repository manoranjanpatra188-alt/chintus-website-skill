# shadcn/ui Production Component Architecture

Synthesized from `shadcn-ui/ui`. Follow these rules whenever building React, Next.js, Vite, or Astro interfaces with Tailwind CSS and shadcn/ui.

## 1. Core Principles

1. **Inspect before building.** Check existing installed components (`npx shadcn@latest info --json` or `components/ui/`) before writing custom markup.
2. **Compose, do not reinvent.** Settings = `Tabs` + `Card` + `FieldGroup`. Dashboards = `Sidebar` + `Card` + `Chart` + `Table`. Command palettes = `Command` inside `Dialog`.
3. **Use built-in variants and semantic tokens.** Prefer `variant="outline"`, `size="sm"`, `bg-primary`, `bg-card`, `text-muted-foreground`, `border-border` over hardcoded colors like `bg-blue-500` or manual `dark:` overrides.
4. **Match project context.** Respect the project's `aliases` (`@/` vs `~/`), `isRSC` (`"use client"` only when hooks/events/browser APIs are needed), `tailwindVersion` (v4 `@theme inline` vs v3 `tailwind.config.js`), `base` (`base`, `radix`, `aria`, or `ui-sdk`), and `iconLibrary`.

## 2. Styling and Tailwind Rules

- Use `className` for layout (spacing, width, alignment), not overriding core component colors or typography.
- **No `space-x-*` or `space-y-*`.** Use `flex gap-*` or `flex flex-col gap-*`.
- **Use `size-*` for squares:** `size-10` instead of `w-10 h-10`.
- **Use `truncate`** instead of `overflow-hidden text-ellipsis whitespace-nowrap`.
- **Use `cn()`** for conditional class merging; never concatenate template-literal ternaries.
- **No manual `z-index` on overlays.** `Dialog`, `Sheet`, `Popover`, and `DropdownMenu` manage their own portals and stacking.

## 3. Strict Component Composition Rules

- **Forms:** Wrap controls in `FieldGroup` + `Field` + `FieldLabel` + `FieldDescription`. Group related checkboxes/radios with `FieldSet` + `FieldLegend`. Mark validation errors with `data-invalid` on `Field` and `aria-invalid` on the input.
- **Input Addons:** Inside `InputGroup`, always use `InputGroupInput`, `InputGroupTextarea`, and `InputGroupAddon` (never raw `Input`).
- **Option Sets (2 to 7 choices):** Use `ToggleGroup` + `ToggleGroupItem` rather than looping `Button` with manual active styling.
- **Grouped Items:** Always wrap `SelectItem` in `SelectGroup`, `DropdownMenuItem` in `DropdownMenuGroup`, and `CommandItem` in `CommandGroup`.
- **Custom Triggers:** Use `asChild` on Radix projects and `render` on Base UI / UI SDK projects.
- **Accessible Overlays:** Every `Dialog`, `Sheet`, and `Drawer` must include `DialogTitle` / `SheetTitle` / `DrawerTitle` (add `className="sr-only"` if visually hidden).
- **Cards:** Use full composition (`CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`).
- **Loading and Feedback:**
  - Button loading state: compose `<Button disabled><Spinner data-icon="inline-start" />Saving</Button>` (no `isLoading` prop).
  - Loading placeholders: use `Skeleton` (no raw `animate-pulse` divs).
  - Empty states: use `Empty`. Callouts: use `Alert`. Dividers: use `Separator` (not `<hr>`). Status pills: use `Badge`.
  - Avatars: always include `AvatarFallback`.
  - Tabs: `TabsTrigger` must live inside `TabsList`.
  - Toasts: use `toast` on Base UI/UI SDK, or `sonner` on Radix/React Aria.
- **Icons inside Components:** Add `data-icon="inline-start"` or `data-icon="inline-end"` to icons inside `Button`, and omit manual `size-4`/`w-4 h-4` classes so the component controls sizing.
- **Chat UI:** Compose `MessageScroller`, `Message`, `Bubble`, `Attachment`, `Marker`, and `Trace`/`TraceLine` instead of hand-rolling chat scroll containers or custom message bubbles.

## 4. Essential CLI Workflow

```bash
# Inspect project config and installed components
npx shadcn@latest info --json

# Search and read official docs before writing code
npx shadcn@latest search @shadcn -q "sidebar"
npx shadcn@latest docs button dialog select

# Preview before adding or updating (never use --overwrite without user approval)
npx shadcn@latest add button card dialog --dry-run
npx shadcn@latest add button --diff button.tsx
npx shadcn@latest add button card dialog
```
