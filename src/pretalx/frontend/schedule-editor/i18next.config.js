// SPDX-FileCopyrightText: 2023-present Tobias Kunze
// SPDX-License-Identifier: Apache-2.0

// Used via the pretalx makemessages command

import { compileTemplate, parse } from 'vue/compiler-sfc'

// i18next-cli only parses JavaScript, not pug, so we have to hand it the compiled
// version of every single-file component. Sigh.
const vueSFC = {
	name: 'vue-sfc',
	onLoad (code, path) {
		if (!path.endsWith('.vue')) return
		const { descriptor } = parse(code, { filename: path })
		const parts = [descriptor.script?.content, descriptor.scriptSetup?.content]
		if (descriptor.template) {
			parts.push(compileTemplate({
				source: descriptor.template.content,
				preprocessLang: descriptor.template.lang,
				// From @vitejs/plugin-vue to stop turning boolean attributes into invalid expressions
				preprocessOptions: { doctype: 'html' },
				filename: path,
				id: path,
			}).code)
		}
		return parts.filter(Boolean).join('\n')
	},
}

export default {
	locales: ['en'],
	extract: {
		input: 'src/**/*.vue',
		output: 'locales/{{language}}/{{namespace}}.json',
		functions: ['$t', '*.$t', 't', '*.t'],
		keySeparator: false,
		nsSeparator: false,
		defaultValue: '',
		sort: false,
	},
	plugins: [vueSFC],
}
