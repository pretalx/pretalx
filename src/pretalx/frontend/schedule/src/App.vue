<!--
SPDX-FileCopyrightText: 2020-present Tobias Kunze
SPDX-License-Identifier: Apache-2.0
-->

<template lang="pug">
.pretalx-schedule(:lang="translationMessages.lang", :dir="translationMessages.dir", :style="{'--scrollparent-width': scrollParentWidth + 'px', '--schedule-max-width': scheduleMaxWidth + 'px', '--pretalx-schedule-header-height': stickyHeaderHeight + 'px'}", :class="showGrid ? ['grid-schedule'] : ['list-schedule']")
	template(v-if="scheduleError")
		.schedule-notice.error
			.notice-message {{ translationMessages.schedule_load_error || 'An error occurred while loading the schedule. Please try again later.' }}
	template(v-else-if="scheduleEmpty")
		.schedule-notice.info
			.notice-message {{ translationMessages.schedule_empty || 'The schedule is not yet available. Please check back later!' }}
	template(v-else-if="schedule")
		.schedule-header(:ref="setStickyHeader")
			filter-bar(
				v-model:currentTimezone="currentTimezone",
				:tracks="schedule?.tracks || []",
				:selectedTrackIds="selectedTrackIds",
				:rooms="availableRooms",
				:selectedRoomIds="selectedRoomIds",
				:languages="availableLanguages",
				:selectedLanguageCodes="selectedLanguageCodes",
				:filterDoNotRecord="filterDoNotRecord",
				:onlyRequiresSignup="onlyRequiresSignup",
				:onlyWithCapacity="onlyWithCapacity",
				:searchQuery="searchQuery",
				:favsCount="favs.length",
				:onlyFavs="onlyFavs",
				:signupsCount="signups.length",
				:onlySignedUp="onlySignedUp",
				:inEventTimezone="inEventTimezone",
				:scheduleTimezone="schedule.timezone",
				:userTimezone="userTimezone",
				:isMobile="isMobile",
				:translationMessages="translationMessages",
				@openFilter="$refs.filterBottomSheet?.showModal()",
				@clearAll="clearAllFilters",
				@toggleFavs="toggleFavs",
				@toggleSignedUp="toggleSignedUp",
				@saveTimezone="saveTimezone"
			)
			.days-wrapper
				bunt-tabs.days(:lang="dateLang", v-if="allDays && allDays.length > 1", ref="tabs", v-model="currentDay" :class="showGrid? ['grid-tabs'] : ['list-tabs']")
					bunt-tab(v-for="day in allDays", :id="day.toISODate()", :key="day.toISODate()", :header="{text: day.toLocaleString(dateFormat)}", @selected="onTabSelected(day)")
					template(v-slot:headerItem="{ text }")
						.bunt-tab-header-item-text(dir="auto") {{ text }}
		template(v-if="sessions.length")
			grid-schedule-wrapper(
				v-if="showGrid",
				ref="gridScheduleWrapper",
				:sessions="sessions",
				:rooms="rooms",
				:days="days",
				:currentDay="currentDay",
				:now="now",
				:hasAmPm="hasAmPm",
				:timezone="currentTimezone",
				:locale="locale",
				:scrollParent="scrollParent",
				:stickyHeaderHeight="stickyHeaderHeight",
				:stickyTopOffset="stickyTopOffset",
				:favs="favs",
				:signups="signups",
				:onHomeServer="onHomeServer",
				@changeDay="setCurrentDay($event)",
				@fav="fav($event)",
				@unfav="unfav($event)")
			linear-schedule(
				v-else,
				ref="linearSchedule",
				:sessions="sessions",
				:rooms="rooms",
				:currentDay="currentDay",
				:now="now",
				:hasAmPm="hasAmPm",
				:timezone="currentTimezone",
				:locale="locale",
				:scrollParent="scrollParent",
				:stickyHeaderHeight="stickyHeaderHeight",
				:stickyTopOffset="stickyTopOffset",
				:favs="favs",
				:signups="signups",
				:onHomeServer="onHomeServer",
				@changeDay="setCurrentDay($event)",
				@fav="fav($event)",
				@unfav="unfav($event)")
			jump-to-now(:visible="showJumpToNow", :label="translationMessages.jump_to_now || 'Jump to now'", @jump="jumpToNow", @dismiss="dismissJumpToNow")
		.schedule-notice.filtered-empty(v-else)
			.notice-message {{ translationMessages.no_matching_sessions || 'No sessions match your current filters.' }}
			button.clear-filters-button(@click="clearAllFilters") {{ translationMessages.clear_filters || 'Clear filters' }}
	bunt-progress-circular(v-else, size="huge", :page="true")
	.error-messages(v-if="errorMessages.length")
		.error-message(v-for="message in errorMessages", :key="message")
			.btn.btn-danger(@click="errorMessages = errorMessages.filter(m => m !== message)") x
			div.message {{ message }}
	#bunt-teleport-target(ref="teleportTarget")
	filter-bottom-sheet(
		ref="filterBottomSheet",
		:tracks="schedule?.tracks || []",
		:selectedTrackIds="selectedTrackIds",
		:rooms="availableRooms",
		:selectedRoomIds="selectedRoomIds",
		:languages="availableLanguages",
		:selectedLanguageCodes="selectedLanguageCodes",
		:tags="availableTags",
		:selectedTagIds="selectedTagIds",
		:hasNonRecordedSessions="hasNonRecordedSessions",
		:filterDoNotRecord="filterDoNotRecord",
		:hasSignupSessions="hasSignupSessions",
		:hasFullSessions="hasFullSessions",
		:onlyRequiresSignup="onlyRequiresSignup",
		:onlyWithCapacity="onlyWithCapacity",
		:searchQuery="searchQuery",
		:isMobile="isMobile",
		:translationMessages="translationMessages",
		@trackToggled="onTrackToggled",
		@roomToggled="onRoomToggled",
		@languageToggled="onLanguageToggled",
		@tagToggled="onTagToggled",
		@doNotRecordToggled="onDoNotRecordToggled",
		@requiresSignupToggled="onRequiresSignupToggled",
		@withCapacityToggled="onWithCapacityToggled",
		@searchQueryChange="onSearchQueryChange",
		@clearAll="clearAllFilters"
	)
	session-modal(
		ref="sessionModal",
		:modalContent="modalContent",
		:currentTimezone="currentTimezone",
		:locale="locale",
		:hasAmPm="hasAmPm",
		:now="now",
		:onHomeServer="onHomeServer",
		:favs="favs",
		:eventUrl="eventUrl",
		:showContentLocale="!!schedule?.show_content_locale",
		:scheduleReleased="!!schedule?.version",
		@toggleFav="favs.includes(modalContent?.contentObject.id) ? unfav(modalContent.contentObject.id) : fav(modalContent.contentObject.id)",
		@showSpeaker="showSpeakerDetails",
		@showSession="showSessionDetails",
		@fav="fav($event)",
		@unfav="unfav($event)"
	)
	.powered-by(v-if="!onHomeServer", v-html="translationMessages.powered_by || poweredByFallback")
</template>
<script>
import { computed } from 'vue'
import { DateTime, Settings } from 'luxon'
import LinearSchedule from '~/components/LinearSchedule'
import GridScheduleWrapper from '~/components/GridScheduleWrapper'
import { ROOM_HEADER_HEIGHT } from '~/components/GridSchedule'
import SessionModal from '~/components/SessionModal'
import FilterBar from '~/components/FilterBar'
import FilterBottomSheet from '~/components/FilterBottomSheet'
import JumpToNow from '~/components/JumpToNow'
import { findScrollParent, getCookie, getLocalizedString, fetchSchedule, getHasAmPm } from '~/utils'

// Matches DAY_START_HOUR in pretalx.schedule.domain.queries.schedule
const SCHEDULE_DAY_START_HOUR = 4

const parsePixels = (value) => {
	const trimmed = (value || '').trim()
	if (!trimmed.endsWith('px')) return 0
	const parsed = Number(trimmed.slice(0, -2))
	return Number.isFinite(parsed) ? parsed : 0
}

export default {
	name: 'PretalxSchedule',
	components: { LinearSchedule, GridScheduleWrapper, SessionModal, FilterBar, FilterBottomSheet, JumpToNow },
	provide () {
		return {
			eventUrl: this.eventUrl,
			widgetLocale: computed(() => this.locale || 'en'),
			dateLang: computed(() => this.dateLang),
			remoteApiUrl: computed(() => this.remoteApiUrl),
			translationMessages: computed(() => this.translationMessages),
			buntTeleportTarget: computed(() => this.$refs.teleportTarget),
			onSessionLinkClick: (event, session) => {
				if (this.onHomeServer) return
				event.preventDefault()

				this.showSessionDetails(session, event)
			}
		}
	},
	props: {
		eventUrl: String,
		locale: String,
		format: {
			type: String,
			default: 'grid'
		},
		version: {
			type: String,
			default: ''
		},
		// List the data that should be displayed, as comma-separated strings
		dateFilter: {
			type: String,
			default: ''
		},
		roomFilter: {
			type: String,
			default: ''
		}
	},
	data () {
		return {
			scrollParentWidth: Infinity,
			stickyHeaderHeight: 0,
			stickyTopOffset: 0,
			schedule: null,
			userTimezone: null,
			now: DateTime.now(),
			currentDay: null,
			currentTimezone: null,
			favs: [],
			signups: [],
			selectedTrackIds: [],
			selectedRoomIds: [],
			selectedLanguageCodes: [],
			selectedTagIds: [],
			filterDoNotRecord: false,
			onlyRequiresSignup: false,
			onlyWithCapacity: false,
			searchQuery: '',
			updatingFromScroll: false,
			onlyFavs: false,
			onlySignedUp: false,
			scheduleError: false,
			scheduleEmpty: false,
			onHomeServer: import.meta.env.MODE !== 'wc',
			loggedIn: false,
			apiUrl: null,
			translationMessages: {},
			poweredByFallback: 'powered by <a href="https://pretalx.com" target="_blank" rel="noopener">pretalx</a>',
			errorMessages: [],
			modalContent: null,
			versionPollInterval: null,
			nowInterval: null,
			parentPollTimeout: null,
			isUnmounted: false,
			jumpToNowDismissed: false,
			initialRenderComplete: false,
		}
	},
	computed: {
		displayDates () {
			return this.dateFilter?.split(',').filter(d => d.length === 10) || []
		},
		displayRooms () {
			return this.roomFilter?.split(',').filter(d => d.length > 0) || []
		},
		scheduleMaxWidth () {
			return this.schedule ? Math.min(this.scrollParentWidth, 78 + this.schedule.rooms.length * 650) : this.scrollParentWidth
		},
		showGrid () {
			// Changes to the 710px cutoff must also be reflected in the static/agenda/_agenda.css file in pretalx-core
			return this.scrollParentWidth > 710 && this.format !== 'list' // if we can't fit two rooms together, switch to list
		},
		scrollPaddingTop () {
			if (!this.stickyHeaderHeight) return 0
			return this.stickyTopOffset + this.stickyHeaderHeight + (this.showGrid ? ROOM_HEADER_HEIGHT : 0)
		},
		roomsLookup () {
			if (!this.schedule) return {}
			return this.schedule.rooms.reduce((acc, room) => { acc[room.id] = room; return acc }, {})
		},
		tracksLookup () {
			if (!this.schedule) return {}
			return this.schedule.tracks.reduce((acc, t) => { acc[t.id] = t; return acc }, {})
		},
		tagsLookup () {
			if (!this.schedule?.tags) return {}
			return this.schedule.tags.reduce((acc, t) => { acc[t.id] = t; return acc }, {})
		},
		filteredTracks () {
			if (this.selectedTrackIds.length === 0 || !this.schedule?.tracks) return []
			return this.schedule.tracks.filter(t => this.selectedTrackIds.includes(t.id))
		},
		availableRooms () {
			if (!this.schedule?.rooms) return []
			if (!this.displayRooms.length) return this.schedule.rooms
			return this.schedule.rooms.filter(room => this.displayRooms.includes(room.id.toString()))
		},
		availableLanguages () {
			if (!this.schedule?.talks) return []
			const languageSet = new Set()
			for (const talk of this.schedule.talks) {
				if (talk.content_locale) {
					languageSet.add(talk.content_locale)
				}
			}
			return Array.from(languageSet).sort()
		},
		isMultilang () {
			return this.availableLanguages.length > 1
		},
		filteredLanguages () {
			if (this.selectedLanguageCodes.length === 0) return []
			return this.selectedLanguageCodes.filter(code => this.availableLanguages.includes(code))
		},
		availableTags () {
			return this.schedule?.tags || []
		},
		hasNonRecordedSessions () {
			if (!this.schedule?.talks) return false
			return this.schedule.talks.some(t => t.do_not_record)
		},
		hasSignupSessions () {
			if (!this.schedule?.talks) return false
			return this.schedule.talks.some(t => !!t.signup_status)
		},
		hasFullSessions () {
			if (!this.schedule?.talks) return false
			return this.schedule.talks.some(t => t.signup_status === 'full')
		},
		isMobile () {
			return this.scrollParentWidth <= 768
		},
		speakersLookup () {
			if (!this.schedule) return {}
			return this.schedule.speakers.reduce((acc, s) => { acc[s.code] = s; return acc }, {})
		},
		sessions () {
			if (!this.schedule || !this.currentTimezone) return []
			const sessions = []
			for (const session of this.schedule.talks.filter(s => s.start)) {
				if (this.onlyFavs && !this.favs.includes(session.code)) continue
				if (this.onlySignedUp && !this.signups.includes(session.code)) continue
				if (this.filteredTracks && this.filteredTracks.length && !this.filteredTracks.find(t => t.id === session.track)) continue
				if (this.selectedRoomIds.length && !this.selectedRoomIds.includes(session.room)) continue
				if (this.filteredLanguages && this.filteredLanguages.length && !this.filteredLanguages.includes(session.content_locale)) continue

				if (this.searchQuery) {
					const searchLower = this.searchQuery.toLowerCase()
					const titleText = getLocalizedString(session.title, this.locale) || ''
					const titleMatch = titleText.toLowerCase().includes(searchLower)
					const speakerMatch = session.speakers?.some(code => {
						const speaker = this.speakersLookup[code]
						return speaker?.name?.toLowerCase().includes(searchLower)
					})
					if (!titleMatch && !speakerMatch) continue
				}

				if (this.selectedTagIds.length && !this.selectedTagIds.some(id => session.tags?.includes(id))) continue

				if (this.filterDoNotRecord && !session.do_not_record) continue
				if (this.onlyRequiresSignup && !session.signup_status) continue
				if (this.onlyWithCapacity && session.signup_status !== 'open') continue

				const start = DateTime.fromISO(session.start, { zone: this.currentTimezone })
				if (this.displayDates?.length && !this.displayDates.includes(start.setZone(this.schedule.timezone).toISODate())) continue
				if (this.displayRooms?.length && !this.displayRooms.includes(session.room.toString())) continue
				sessions.push(this.buildSession(session))
			}
			sessions.sort((a, b) => a.start.diff(b.start))
			return sessions
		},
		rooms () {
			return this.schedule.rooms.filter(r => this.sessions.some(s => s.room === r))
		},
		days () {
			if (!this.sessions) return
			let days = []
			for (const session of this.sessions) {
				const day = session.start.setZone(this.currentTimezone).startOf('day')
				if (!days.find(d => d.ts === day.ts)) days.push(day)
			}
			days.sort((a, b) => a.diff(b))
			return days
		},
		allDays () {
			if (!this.schedule?.talks || !this.currentTimezone) return []
			const days = []
			for (const talk of this.schedule.talks) {
				if (!talk.start) continue
				const start = DateTime.fromISO(talk.start)
				if (this.displayDates?.length && !this.displayDates.includes(start.setZone(this.schedule.timezone).toISODate())) continue
				const day = start.setZone(this.currentTimezone).startOf('day')
				if (!days.find(d => d.ts === day.ts)) days.push(day)
			}
			days.sort((a, b) => a.diff(b))
			return days
		},
		inEventTimezone () {
			return this.matchesScheduleTimezone(this.userTimezone) && this.matchesScheduleTimezone(this.currentTimezone)
		},
		dateFormat () {
			const format = { day: 'numeric', month: 'short' }
			if (this.showGrid) {
				// Mobile schedules always omit the weekday to preserve space, for others, we start
				// shortening the weekday if the schedule gets unwieldy (but we shorten the month name first)
				if (this.allDays && (!this.allDays.length || this.allDays.length <= 7)) {
					format.weekday = 'long'
				} else {
					format.weekday = 'short'
				}
			}
			if ((this.allDays && this.allDays.length <= 5) || (this.showGrid && this.schedule && this.schedule.rooms.length > 2)) {
				// If we have fewer than five days or if we're on a sizeable grid schedule, we can show the long month name
				format.month = 'long'
			}
			return format
		},
		hasAmPm () {
			return getHasAmPm(this.locale)
		},
		dateLang () {
			return new Intl.DateTimeFormat(this.locale).resolvedOptions().locale
		},
		scheduleEnd () {
			// Sessions are sorted by start, so the last one is not necessarily the last to end.
			if (!this.sessions || !this.sessions.length) return null
			let end = this.sessions[0].end
			for (const session of this.sessions) {
				if (session.end > end) end = session.end
			}
			return end
		},
		hasNow () {
			// Check if "now" is within the schedule timespan
			if (!this.sessions || !this.sessions.length) return false
			return this.now >= this.sessions[0].start && this.now <= this.scheduleEnd
		},
		showJumpToNow () {
			return this.hasNow && !this.jumpToNowDismissed
		},
		eventSlug () {
			let url = ''
			if (this.eventUrl.startsWith('http')) {
				url = new URL(this.eventUrl)
			} else {
				url = new URL('http://example.org/' + this.eventUrl)
			}
			return url.pathname.replace(/\//g, '')
		},
		remoteApiUrl () {
			if (!this.eventUrl) return ''
			const eventUrlObj = new URL(this.eventUrl)
			return `${eventUrlObj.protocol}//${eventUrlObj.host}/api/events/${this.eventSlug}/`
		},
	},
	watch: {
		currentTimezone () {
			// When timezone changes, select the first day
			this.$nextTick(() => {
				this.setCurrentDay(this.days[0])
			})
		},
		scrollPaddingTop: 'applyScrollPadding'
	},
	async created () {
		Settings.defaultLocale = this.locale
		this.userTimezone = DateTime.local().zoneName

		if (document.body?.dataset.pretalxLoggedIn === 'true') {
			this.loggedIn = true
		}

		try {
			this.schedule = await fetchSchedule(this.eventUrl, this.version)
		} catch (e) {
			this.scheduleError = true
			return
		}
		if (this.isUnmounted) return
		if (!this.schedule.talks.length) {
			this.scheduleEmpty = true
			return
		}
		let storedTimezone = null
		try {
			storedTimezone = localStorage.getItem(`${this.eventSlug}_timezone`)
		} catch {
			// localStorage can be unavailable (blocked site data, sandboxed iframes)
		}
		this.currentTimezone = storedTimezone && DateTime.local({ zone: storedTimezone }).isValid ? storedTimezone : this.schedule.timezone
		const linkedDay = this.dayFromLocationHash()
		this.currentDay = (linkedDay || this.days[0]).toISODate()
		this.now = DateTime.local({ zone: this.currentTimezone })
		this.nowInterval = setInterval(() => this.now = DateTime.local({ zone: this.currentTimezone }), 30000)
		if (!this.scrollParentResizeObserver) {
			await this.$nextTick()
			this.onWindowResize()
		}

		// set API URL before loading favs
		this.apiUrl = window.location.origin + '/api/events/' + this.eventSlug + '/'
		this.favs = this.pruneCodes(await this.loadFavs(), this.schedule)
		this.signups = await this.loadSignups()

		if (this.isUnmounted) return

		this.versionPollInterval = setInterval(() => {
			this.checkForScheduleUpdate()
		},  5 * 60 * 1000)

		this.$nextTick(() => {
			this.initialRenderComplete = true
			if (linkedDay) this.changeDay(linkedDay)
		})
	},
	async mounted () {
		// We block until we have either a regular parent or a shadow DOM parent
		await new Promise((resolve) => {
			const poll = () => {
				if (this.isUnmounted) return resolve()
				if (this.$el.parentElement || this.$el.getRootNode().host) return resolve()
				this.parentPollTimeout = setTimeout(poll, 100)
			}
			poll()
		})
		if (this.isUnmounted) return
		this.scrollParent = findScrollParent(this.$el.parentElement || this.$el.getRootNode().host)
		if (this.scrollParent) {
			this.scrollParentResizeObserver = new ResizeObserver(this.onScrollParentResize)
			this.scrollParentResizeObserver.observe(this.scrollParent)
			this.scrollParentWidth = this.scrollParent.offsetWidth
		} else { // scrolling document
			window.addEventListener('resize', this.onWindowResize)
			this.onWindowResize()
		}
		this.applyScrollPadding()
		// Fetch translation messages
		if (this.eventUrl) {
			try {
				const lang = this.locale || 'en'
				const baseUrl = this.eventUrl.endsWith('/') ? this.eventUrl : `${this.eventUrl}/`
				const messagesUrl = `${baseUrl}schedule/widget/messages.json?lang=${encodeURIComponent(lang)}`
				const response = await fetch(messagesUrl)
				if (response.ok) {
					const messages = await response.json()
					if (messages && typeof messages === 'object') {
						this.translationMessages = messages
					}
				}
			} catch {
				// Silently fail - fallback English strings will be used
			}
		}
	},
	beforeUnmount () {
		this.isUnmounted = true
		if (this.parentPollTimeout) {
			clearTimeout(this.parentPollTimeout)
			this.parentPollTimeout = null
		}
		if (this.versionPollInterval) {
			clearInterval(this.versionPollInterval)
			this.versionPollInterval = null
		}
		if (this.nowInterval) {
			clearInterval(this.nowInterval)
			this.nowInterval = null
		}
		if (this.scrollParentResizeObserver) {
			this.scrollParentResizeObserver.disconnect()
			this.scrollParentResizeObserver = null
		}
		window.removeEventListener('resize', this.onWindowResize)
		this.restoreScrollPadding()
	},
	methods: {
		dayFromLocationHash () {
			const hash = window.location?.hash?.slice(1)
			if (!hash || !/^\d{4}-\d{2}-\d{2}$/.test(hash)) return null
			return this.days.find(day => day.toISODate() === hash) || null
		},
		setCurrentDay (day) {
			// Find best match among days, because timezones can muddle this
			// This is called from scroll detection - should not trigger auto-scroll
			const matchingDays = this.days.filter(d => d.ts === day.ts)
			if (matchingDays.length) {
				this.updatingFromScroll = true
				this.currentDay = matchingDays[0].toISODate()
				this.$nextTick(() => {
					this.updatingFromScroll = false
				})
			} else {
				const isoMatchingDays = this.days.filter(d => d.toISODate() === day.toISODate())
				if (isoMatchingDays.length) {
					this.updatingFromScroll = true
					this.currentDay = isoMatchingDays[0].toISODate()
					this.$nextTick(() => {
						this.updatingFromScroll = false
					})
				}
			}
		},
		onTabSelected (day) {
			if (this.updatingFromScroll || !this.initialRenderComplete) {
				return
			}
			this.changeDay(day)
		},
		changeDay (day) {
			this.currentDay = day.startOf('day').toISODate()
			// Manually trigger scroll in schedule components
			if (this.$refs.gridScheduleWrapper && this.$refs.gridScheduleWrapper.changeDay) {
				this.$refs.gridScheduleWrapper.changeDay(day.toISODate())
			}
			if (this.$refs.linearSchedule && this.$refs.linearSchedule.changeDay) {
				this.$refs.linearSchedule.changeDay(day.toISODate())
			}
		},
		onWindowResize () {
			this.scrollParentWidth = document.body.offsetWidth
		},
		saveTimezone () {
			try {
				localStorage.setItem(`${this.eventSlug}_timezone`, this.currentTimezone)
			} catch {
				// localStorage can be unavailable
			}
		},
		matchesScheduleTimezone (timezone) {
			// Two timezones are interchangeable if they have the same UTC offset on
			// every day. This helps us catch countries switching to DST at different
			// times.
			if (!timezone || !this.schedule?.timezone) return false
			if (timezone === this.schedule.timezone) return true
			return this.allDays.every(day => [day, day.endOf('day')].every(
				instant => instant.setZone(timezone).offset === instant.setZone(this.schedule.timezone).offset
			))
		},
		onScrollParentResize (entries) {
			this.scrollParentWidth = entries[0].contentRect.width
		},
		setStickyHeader (element) {
			if (this.stickyHeaderResizeObserver) {
				this.stickyHeaderResizeObserver.disconnect()
				this.stickyHeaderResizeObserver = null
			}
			if (!element) {
				this.stickyHeaderHeight = 0
				this.stickyTopOffset = 0
				return
			}
			this.measureStickyHeader(element)
			this.stickyHeaderResizeObserver = new ResizeObserver(this.onStickyHeaderResize)
			this.stickyHeaderResizeObserver.observe(element)
		},
		onStickyHeaderResize (entries) {
			this.measureStickyHeader(entries[0].target)
		},
		measureStickyHeader (element) {
			this.stickyHeaderHeight = element.offsetHeight
			this.stickyTopOffset = parsePixels(getComputedStyle(element).top)
		},
		applyScrollPadding () {
			const element = this.scrollParent || document.scrollingElement
			if (this.scrollPaddingElement !== element) this.restoreScrollPadding()
			if (!element) return
			if (!this.scrollPaddingTop) {
				this.restoreScrollPadding()
				return
			}
			if (!this.scrollPaddingElement) {
				this.previousScrollPaddingTop = element.style.scrollPaddingTop
				this.scrollPaddingElement = element
			}
			element.style.scrollPaddingTop = `${this.scrollPaddingTop}px`
		},
		restoreScrollPadding () {
			if (!this.scrollPaddingElement) return
			this.scrollPaddingElement.style.scrollPaddingTop = this.previousScrollPaddingTop
			this.scrollPaddingElement = null
			this.previousScrollPaddingTop = ''
		},
		async remoteApiRequest (path, method, data) {
			const eventUrlObj = new URL(this.eventUrl)
			const baseUrl = `${eventUrlObj.protocol}//${eventUrlObj.host}/api/events/${this.eventSlug}/`
			return this.apiRequest(path, method, data, baseUrl)
		},
		async apiRequest (path, method, data, baseUrl) {
			const base = baseUrl || this.apiUrl
			const url = `${base}${path}`
			const headers = new Headers()
			if (this.onHomeServer) {
				headers.append('Content-Type', 'application/json')
			}
			if (method === 'POST' || method === 'DELETE') {
				const csrfToken = getCookie('pretalx_csrftoken')
				if (csrfToken) headers.append('X-CSRFToken', csrfToken)
			}
			const response = await fetch(url, {
				method,
				headers,
				body: JSON.stringify(data),
				credentials: this.onHomeServer ? 'same-origin' : 'omit'
			})
			if (!response.ok) {
				throw new Error(`HTTP error! status: ${response.status}`)
			}
			return response.json()
		},
		async loadSignups () {
			// Signups are only available when we are on the home server
			// (not in the widget) AND logged in.
			if (!this.loggedIn || !this.onHomeServer) return []
			try {
				return await this.apiRequest('submissions/signups/', 'GET')
			} catch (e) {
				console.error('Failed to load signups:', e)
				this.pushErrorMessage(this.translationMessages.signups_not_loaded)
				return []
			}
		},
		async loadFavs () {
			let favs = []
			try {
				favs = JSON.parse(localStorage.getItem(`${this.eventSlug}_favs`))
			} catch {
				// localStorage can be unavailable or contain invalid JSON
			}
			if (!Array.isArray(favs)) favs = []
			if (this.loggedIn) {
				const localFavs = favs
				try {
					favs = await this.apiRequest('submissions/favourites/', 'GET').then(data => {
						const toFav = localFavs.filter(e => !data.includes(e))
						toFav.forEach(e => this.apiRequest(`submissions/${e}/favourite/`, 'POST').catch())
						return data
					}).catch(e => {
						this.pushErrorMessage(this.translationMessages.favs_not_saved)
						return localFavs
					})
				} catch (e) {
					this.pushErrorMessage(this.translationMessages.favs_not_saved)
					favs = localFavs
				}
			}
			return favs
		},
		pushErrorMessage (message) {
			if (!message || !message.length) return
			if (this.errorMessages.includes(message)) return
			this.errorMessages.push(message)
		},
		pruneCodes (codes, schedule) {
			// Drop talk codes that aren't in the current schedule.
			// We do not push the pruned list of favs back to the server, so that
			// a previously-faved session that is removed in one schedule release
			// remains faved if it reappears.
			if (!Array.isArray(codes)) return []
			const talks = schedule.talks || []
			const talkIds = talks.map(e => e.code)
			return codes.filter(e => talkIds.includes(e))
		},
		saveFavs () {
			try {
				localStorage.setItem(`${this.eventSlug}_favs`, JSON.stringify(this.favs))
			} catch {
				// localStorage can be unavailable
			}
		},
		fav (id) {
			if (!this.favs.includes(id)) {
				this.favs.push(id)
				this.saveFavs()
			}
			if (this.loggedIn) {
				this.apiRequest(`submissions/${id}/favourite/`, 'POST').catch(e => {
					this.pushErrorMessage(this.translationMessages.favs_not_saved)
				})
			} else if (this.onHomeServer) {
				this.pushErrorMessage(this.translationMessages.favs_not_logged_in)
			}
		},
		unfav (id) {
			this.favs = this.favs.filter(elem => elem !== id)
			this.saveFavs()
			if (this.loggedIn) {
				this.apiRequest(`submissions/${id}/favourite/`, 'DELETE').catch(e => {
					this.pushErrorMessage(this.translationMessages.favs_not_saved)
				})
			} else if (this.onHomeServer) {
				this.pushErrorMessage(this.translationMessages.favs_not_logged_in)
			}
			if (!this.favs.length) this.onlyFavs = false
		},
		async fetchSpeakerApiContentIfNeeded (speakerCode) {
			const speakerObj = this.speakersLookup[speakerCode]
			if (!speakerObj) {
				console.warn(`Speaker with code ${speakerCode} not found in speakersLookup.`)
				return
			}

			if (speakerObj.apiContent || speakerObj.isLoadingApiContent) {
				return // Already fetched or currently fetching
			}

			speakerObj.isLoadingApiContent = true
			try {
				const apiData = await this.remoteApiRequest(`speakers/${speakerCode}/?expand=answers.question,answers.options`, 'GET')
				speakerObj.apiContent = apiData
			} catch (e) {
				console.error(`Failed to fetch API content for speaker ${speakerCode}:`, e)
				// Potentially set an error flag on speakerObj if needed for UI
			} finally {
				speakerObj.isLoadingApiContent = false
			}
		},
		async showSpeakerDetails(speaker, ev) {
			ev.preventDefault()
			const speakerObj = this.speakersLookup[speaker.code];
			if (!speakerObj) {
				console.warn(`Speaker ${speaker.code} not found for details view.`);
				return;
			}

			const speakerSessions = this.sessions.filter(session =>
				session.speakers?.some(s => s.code === speaker.code)
			)

			// Show speaker immediately with loading state
			this.modalContent = {
				contentType: 'speaker',
				contentObject: {
					...speakerObj,
					sessions: speakerSessions.map(s => ({...s, faved: this.favs.includes(s.id)})),
					isLoading: !speakerObj.apiContent
				}
			}
			this.$refs.sessionModal?.showModal()

			// Attempt to fetch/refresh speaker's apiContent.
			// The helper method handles "already fetched" or "currently fetching" internally.
			await this.fetchSpeakerApiContentIfNeeded(speaker.code)

			// After the fetch attempt, speakerObj in speakersLookup might have been updated.
			// Re-set modalContent to reflect the latest state and turn off modal's isLoading.
			if (this.modalContent && this.modalContent.contentType === 'speaker' && this.modalContent.contentObject.code === speaker.code) {
				this.modalContent = {
					contentType: 'speaker',
					contentObject: {
						...this.speakersLookup[speaker.code], // Use the potentially updated speakerObj
						sessions: speakerSessions.map(s => ({...s, faved: this.favs.includes(s.id)})),
						isLoading: false // Fetch attempt is done, modal's own spinner can be turned off.
										 // Content visibility (biography) depends on speakerObj.apiContent.
					}
				}
			}
		},
		buildSession (talk) {
			return {
				id: talk.code,
				title: talk.title,
				abstract: talk.abstract,
				do_not_record: talk.do_not_record,
				signup_status: talk.signup_status,
				content_locale: talk.content_locale,
				content_lang: talk.content_lang,
				start: DateTime.fromISO(talk.start, { zone: this.currentTimezone }),
				end: DateTime.fromISO(talk.end, { zone: this.currentTimezone }),
				speakers: talk.speakers?.map(s => this.speakersLookup[s]),
				track: this.tracksLookup[talk.track],
				tags: talk.tags?.map(id => this.tagsLookup[id]).filter(Boolean) || [],
				room: this.roomsLookup[talk.room]
			}
		},
		// Previous/next session in the same room and sessions running in parallel,
		// mirroring room_neighbour_slots()/parallel_slots() on the server.
		sessionNeighbours (session) {
			const slots = this.schedule.talks
				.filter(talk => talk.code && talk.start && talk.end && talk.room)
				.map(talk => ({
					talk,
					start: DateTime.fromISO(talk.start, { zone: this.currentTimezone }),
					end: DateTime.fromISO(talk.end, { zone: this.currentTimezone })
				}))
			const ownSlots = slots.filter(slot => slot.talk.code === session.id)
			if (ownSlots.length !== 1) return null
			const slot = ownSlots[0]
			// The schedule day rolls over at 04:00, so late-night sessions stay
			// grouped with the day they belong to.
			let dayStart = slot.start.set({ hour: SCHEDULE_DAY_START_HOUR, minute: 0, second: 0, millisecond: 0 })
			if (slot.start.hour < SCHEDULE_DAY_START_HOUR) dayStart = dayStart.minus({ days: 1 })
			const dayEnd = dayStart.plus({ days: 1 })
			const sameRoom = slots.filter(other => other !== slot && other.talk.room === slot.talk.room && other.start >= dayStart && other.start < dayEnd)
			const previous = sameRoom.filter(other => other.start < slot.start).sort((a, b) => b.start - a.start)[0]
			const next = sameRoom.filter(other => other.start > slot.start).sort((a, b) => a.start - b.start)[0]
			const parallel = slots
				.filter(other => other.talk.code !== slot.talk.code && other.start < slot.end && other.end > slot.start)
				.sort((a, b) => a.start - b.start)
			return {
				previous: previous ? this.buildSession(previous.talk) : null,
				next: next ? this.buildSession(next.talk) : null,
				parallel: parallel.map(other => this.buildSession(other.talk))
			}
		},
		async showSessionDetails(session, ev) {
			ev.preventDefault()

			// Find the talk in the schedule
			const talk = this.schedule.talks.find(t => t.code === session.id)
			// Other slots of the same submission, for multi-slot sessions
			const otherSlots = this.schedule.talks
				.filter(t => t.code === session.id && t.start && (DateTime.fromISO(t.start, { zone: this.currentTimezone }).toMillis() !== session.start.toMillis() || this.roomsLookup[t.room] !== session.room))
				.map(t => ({
					start: DateTime.fromISO(t.start, { zone: this.currentTimezone }),
					end: DateTime.fromISO(t.end, { zone: this.currentTimezone }),
					room: this.roomsLookup[t.room]
				}))

			const neighbours = this.sessionNeighbours(session)

			// Show session immediately with loading state
			this.modalContent = {
				contentType: 'session',
				contentObject: {
					...session,
					otherSlots,
					neighbours,
					apiContent: talk.apiContent,
					isLoading: !talk.apiContent
				}
			}
			this.$refs.sessionModal?.showModal()

			// Fetch additional data if needed
			if (!talk.apiContent) {
				try {
					// Ensure isLoading is true for the session description part
					if (this.modalContent && this.modalContent.contentType === 'session' && this.modalContent.contentObject.id === session.id) {
						this.modalContent.contentObject.isLoading = true;
					}
					talk.apiContent = await this.remoteApiRequest(`submissions/${session.id}/?expand=answers.question,answers.options,resources,submission_type`, 'GET')
					// Update content with fetched description if we are still on the same session
					if (this.modalContent && this.modalContent.contentType === 'session' && this.modalContent.contentObject.id === session.id) {
						this.modalContent = {
							contentType: 'session',
							contentObject: {
								...session,
								otherSlots,
								neighbours,
								apiContent: talk.apiContent,
								isLoading: false
							}
						}
					}
				} catch (e) {
					console.error('Failed to fetch session details:', e)
					if (this.modalContent && this.modalContent.contentType === 'session' && this.modalContent.contentObject.id === session.id) {
						this.modalContent.contentObject.isLoading = false
					}
				}
			}

			// Asynchronously fetch speaker biographies for all speakers in this session
			if (session.speakers && session.speakers.length > 0) {
				const speakerFetchPromises = session.speakers.map(spk =>
					this.fetchSpeakerApiContentIfNeeded(spk.code)
				);
				// We don't need to await these here; they will update speaker objects reactively.
				// Errors are logged by the helper.
				Promise.allSettled(speakerFetchPromises);
			}
		},
		jumpToNow () {
			if (this.$refs.gridScheduleWrapper && this.$refs.gridScheduleWrapper.scrollToNow) {
				this.$refs.gridScheduleWrapper.scrollToNow()
			}
			if (this.$refs.linearSchedule && this.$refs.linearSchedule.scrollToNow) {
				this.$refs.linearSchedule.scrollToNow()
			}
			this.jumpToNowDismissed = true
		},
		dismissJumpToNow () {
			this.jumpToNowDismissed = true
		},
		onTrackToggled (trackId) {
			if (this.selectedTrackIds.includes(trackId)) {
				this.selectedTrackIds = this.selectedTrackIds.filter(id => id !== trackId)
			} else {
				this.selectedTrackIds.push(trackId)
			}
		},
		onRoomToggled (roomId) {
			if (this.selectedRoomIds.includes(roomId)) {
				this.selectedRoomIds = this.selectedRoomIds.filter(id => id !== roomId)
			} else {
				this.selectedRoomIds.push(roomId)
			}
		},
		onLanguageToggled (languageCode) {
			if (this.selectedLanguageCodes.includes(languageCode)) {
				this.selectedLanguageCodes = this.selectedLanguageCodes.filter(code => code !== languageCode)
			} else {
				this.selectedLanguageCodes.push(languageCode)
			}
		},
		onTagToggled (tagId) {
			if (this.selectedTagIds.includes(tagId)) {
				this.selectedTagIds = this.selectedTagIds.filter(id => id !== tagId)
			} else {
				this.selectedTagIds.push(tagId)
			}
		},
		onSearchQueryChange (query) {
			this.searchQuery = query
		},
		onDoNotRecordToggled () {
			this.filterDoNotRecord = !this.filterDoNotRecord
		},
		clearAllFilters () {
			this.selectedTrackIds = []
			this.selectedRoomIds = []
			this.selectedLanguageCodes = []
			this.selectedTagIds = []
			this.filterDoNotRecord = false
			this.onlyRequiresSignup = false
			this.onlyWithCapacity = false
			this.searchQuery = ''
			this.onlyFavs = false
			this.onlySignedUp = false
		},
		toggleFavs () {
			this.onlyFavs = !this.onlyFavs
		},
		toggleSignedUp () {
			this.onlySignedUp = !this.onlySignedUp
		},
		onRequiresSignupToggled () {
			this.onlyRequiresSignup = !this.onlyRequiresSignup
			if (!this.onlyRequiresSignup) this.onlyWithCapacity = false
		},
		onWithCapacityToggled () {
			this.onlyWithCapacity = !this.onlyWithCapacity
		},
		async checkForScheduleUpdate () {
			if (!this.schedule || !this.remoteApiUrl) return

			try {
				const response = await fetch(`${this.remoteApiUrl}schedules/by-version/?latest=1`, {
					credentials: this.onHomeServer ? 'same-origin' : 'omit'
				})

				if (response.ok) {
					const latestUrl = await response.text()

					if (latestUrl.trim()) {
						const expectedPath = `/schedules/${this.schedule.schedule_id}/`

						if (!latestUrl.endsWith(expectedPath)) {
							console.log(`New schedule version detected, URL: ${latestUrl}`)
							await this.refetchSchedule()
						}
					}
				}
			} catch (error) { }
		},
		async refetchSchedule () {
			try {
				const newSchedule = await fetchSchedule(this.eventUrl, this.version)

				if (!newSchedule.talks.length) {
					console.error('Refetched schedule has no talks')
					return
				}

				this.schedule = newSchedule

				this.selectedTrackIds = this.selectedTrackIds.filter(id =>
					this.schedule.tracks.some(t => t.id === id)
				)
				this.selectedRoomIds = this.selectedRoomIds.filter(id =>
					this.availableRooms.some(room => room.id === id)
				)
				this.selectedLanguageCodes = this.selectedLanguageCodes.filter(code =>
					this.availableLanguages.includes(code)
				)
				this.selectedTagIds = this.selectedTagIds.filter(id =>
					this.availableTags.some(t => t.id === id)
				)
				this.favs = this.pruneCodes(this.favs, this.schedule)

				console.log(`Schedule updated to version ${this.schedule.version || 'unknown'}`)
			} catch (error) {
				console.error('Failed to refetch schedule:', error)
			}
		}
	}
}
</script>
<style lang="stylus">
@import 'styles/global.styl'
.schedule-notice
	font-size: 18px
	text-align: center
	padding: 32px
	&.error
		color: $clr-error
	&.info
		color: $clr-grey-600
	&.filtered-empty
		color: $clr-grey-600
		padding-top: 48px
		.clear-filters-button
			margin-top: 16px
			padding: 10px 20px
			background-color: var(--pretalx-clr-primary)
			color: white
			border: none
			border-radius: 6px
			font-size: 14px
			font-weight: 500
			cursor: pointer
			&:hover
				opacity: 0.9
	.notice-message
		margin-top: 16px

.pretalx-schedule, dialog.pretalx-modal
	color: rgb(13 15 16)

.pretalx-schedule
	display: flex
	flex-direction: column
	min-height: 0
	height: 100%
	font-size: 14px
	background-color: $clr-grey-50
	--pretalx-clr-text: rgb(13,15,16)
	&.grid-schedule
		min-width: min-content
		max-width: var(--schedule-max-width)
		margin: 0 auto
		// Placing tabs in the middle of the viewport rather than scrolling out of view
		.days
			position: sticky
			inset-inline-start: 0
			margin: 0
		.powered-by
			align-self: stretch
			position: sticky
			inset-inline-start: 0
			max-width: var(--schedule-max-width)
	&.list-schedule
		min-width: 0
	.schedule-header
		display: flex
		flex-direction: column
		width: 100%
		background-color: $clr-grey-50
		border-bottom: border-separator()
		position: sticky
		top: var(--pretalx-sticky-top-offset, 0px)
		z-index: 30
	.days-wrapper
		background-color: $clr-white
		width: 100%
	.days
		background-color: $clr-white
		tabs-style(active-color: var(--pretalx-clr-primary), indicator-color: var(--pretalx-clr-primary), background-color: transparent)
		overflow-x: auto
		margin: 0 auto
		flex: none
		min-width: 0
		max-width: var(--schedule-max-width)
		height: 48px
		.bunt-tabs-header
			min-width: min-content
		.bunt-tabs-header-items
			justify-content: center
			min-width: min-content
			.bunt-tab-header-item
				min-width: min-content
			.bunt-tab-header-item-text
				white-space: nowrap
.error-messages
	position: fixed
	width: 250px
	bottom: 0
	right: 0
	padding: 12px
	z-index: 1000
	.error-message
		padding: 8px
		color: $clr-danger
		background-color: $clr-white
		border: 2px solid $clr-danger
		border-radius: 6px
		box-shadow: 0 2px 4px rgba(0,0,0,0.2)
		margin-top: 8px
		position: relative
		.btn
			border: 1px solid $clr-danger
			border-radius: 2px
			box-shadow: 1px 1px 2px rgba(0,0,0,0.2)
			width: 18px
			height: 18px
			position: absolute
			top: 4px
			right: 4px
			display: flex
			justify-content: center
			align-items: center
			cursor: pointer
		.message
			margin-right: 22px
.powered-by
	text-align: center
	color: $clr-grey-600
	font-size: 12px
	margin-top: 16px
	margin-bottom: 16px
	a
		transition: all 0.1s ease-in
		font-weight: bold
		color: $clr-grey-600
		text-decoration: none
	a:hover
		color: #3aa57c

</style>
